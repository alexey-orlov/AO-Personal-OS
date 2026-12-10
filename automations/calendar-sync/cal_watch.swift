// cal_watch.swift — calendar-sync's watcher: a faceless app (no window, no Dock icon) that starts a
// sync tick a few seconds after any change in Apple Calendar, and once a minute otherwise (Google can't
// notify this Mac, so the tick asks it). A tick is `run.sh tick`, which runs a full pass only when one is
// due and prints nothing when none is. All sync logic lives in run.sh / run.py; this app only decides
// WHEN, so it rarely needs a rebuild (a rebuild changes its ad-hoc signature, and macOS then asks again
// for Calendar + Documents access).
//
// Built and installed by setup.sh as ~/Applications/CalendarSyncWatch.app; the launchd agent
// com.user.calendar-sync.watch starts it with `open -g -j -W … --args …` and restarts it if it exits.
// Its Calendar and Documents grants (two prompts on its first run) pass to run.sh and all it starts.
// Args: --run <run.sh> [--log <file>] [--every 60] [--quiet 5] [--cap 30] [--timeout 300]
import EventKit
import Foundation

var runScript = ""
var logPath = NSString(string: "~/Library/Logs/calendar-sync/host.log").expandingTildeInPath
var every: TimeInterval = 60      // seconds between ticks when nothing changes
var quiet: TimeInterval = 5       // after a change, wait this long without another change...
var cap: TimeInterval = 30        // ...but never longer than this after the first one
var timeoutSecs: TimeInterval = 300

let argv = Array(CommandLine.arguments.dropFirst())
var ai = 0
while ai < argv.count {
    let k = argv[ai], v = ai + 1 < argv.count ? argv[ai + 1] : ""
    switch k {
    case "--run": runScript = v
    case "--log": logPath = NSString(string: v).expandingTildeInPath
    case "--every": every = TimeInterval(v) ?? every
    case "--quiet": quiet = TimeInterval(v) ?? quiet
    case "--cap": cap = TimeInterval(v) ?? cap
    case "--timeout": timeoutSecs = TimeInterval(v) ?? timeoutSecs
    default: break        // `open` may add its own arguments (-psn_…); ignore anything unknown
    }
    ai += k.hasPrefix("--") ? 2 : 1
}

let stamp = ISO8601DateFormatter()
func log(_ s: String) {
    let line = "\(stamp.string(from: Date())) watch: \(s)\n"
    if let h = FileHandle(forWritingAtPath: logPath) {
        h.seekToEndOfFile(); h.write(line.data(using: .utf8)!); h.closeFile()
    } else {
        FileManager.default.createFile(atPath: logPath, contents: line.data(using: .utf8))
    }
}

/// A macOS notification, only to report a failure (an unattended job leaves nothing else on screen).
func notify(_ msg: String) {
    let p = Process()
    p.executableURL = URL(fileURLWithPath: "/usr/bin/osascript")
    p.arguments = ["-e", "display notification \"\(msg)\" with title \"calendar-sync\""]
    try? p.run()
}

final class Watcher {
    let store = EKEventStore()
    var child: Process?
    var childStarted = Date.distantPast
    var pending = false            // a tick was asked for while one was running
    var debounce: Timer?
    var firstChange: Date?
    var failures = 0
    var lastAlert = Date.distantPast

    func start() {
        guard !runScript.isEmpty else { log("no --run given; exiting"); exit(2) }
        try? FileManager.default.createDirectory(atPath: (logPath as NSString).deletingLastPathComponent,
                                                 withIntermediateDirectories: true)
        let granted: (Bool, Error?) -> Void = { ok, err in
            DispatchQueue.main.async {
                log("started (every \(Int(every))s); Calendar access \(ok ? "granted" : "DENIED \(err.map { "\($0)" } ?? "")")")
                if ok { self.store.reset() }   // pick up the grant, so change notifications flow
            }
        }
        if #available(macOS 14.0, *) { store.requestFullAccessToEvents(completion: granted) }
        else { store.requestAccess(to: .event, completion: granted) }
        NotificationCenter.default.addObserver(forName: .EKEventStoreChanged, object: store, queue: .main) { _ in
            self.changed()
        }
        Timer.scheduledTimer(withTimeInterval: every, repeats: true) { _ in self.tick() }
        tick()
    }

    /// Apple Calendar changed (Exchange sync wrote to it): tick once the changes settle.
    func changed() {
        let now = Date()
        if firstChange == nil { firstChange = now }
        debounce?.invalidate()
        let wait = max(0.5, min(quiet, cap - now.timeIntervalSince(firstChange!)))
        debounce = Timer.scheduledTimer(withTimeInterval: wait, repeats: false) { _ in
            self.firstChange = nil
            self.tick()
        }
    }

    func tick() {
        if let c = child, c.isRunning {
            if Date().timeIntervalSince(childStarted) > timeoutSecs {
                log("tick still running after \(Int(timeoutSecs))s; stopping it")
                c.terminate()
            }
            pending = true
            return
        }
        rotateLog()
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/bin/bash")
        p.arguments = [runScript, "tick"]
        var env = ProcessInfo.processInfo.environment
        env["PATH"] = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"   // Terminal's python3
        env["LANG"] = "en_US.UTF-8"
        p.environment = env
        if !FileManager.default.fileExists(atPath: logPath) {
            FileManager.default.createFile(atPath: logPath, contents: nil)
        }
        let out = FileHandle(forWritingAtPath: logPath)
        out?.seekToEndOfFile()
        p.standardOutput = out
        p.standardError = out
        p.terminationHandler = { proc in
            DispatchQueue.main.async {
                out?.closeFile()
                self.finished(proc.terminationStatus)
            }
        }
        do {
            try p.run()
            child = p
            childStarted = Date()
        } catch {
            out?.closeFile()
            finished(-1)
            log("cannot start run.sh: \(error)")
        }
    }

    func finished(_ code: Int32) {
        child = nil
        if code == 0 {
            failures = 0
        } else {
            failures += 1
            log("tick exit \(code) (\(failures) in a row)")
            // Three failed ticks in a row is a real failure, not a blip; say so at most every 6 hours.
            if failures >= 3, Date().timeIntervalSince(lastAlert) > 6 * 3600 {
                lastAlert = Date()
                notify("The sync keeps failing. Details: ~/Library/Logs/calendar-sync/host.log")
            }
        }
        if pending {
            pending = false
            DispatchQueue.main.asyncAfter(deadline: .now() + 2) { self.tick() }
        }
    }

    /// Keep the shared log under ~5 MB: one previous copy is kept as host.log.1.
    func rotateLog() {
        let fm = FileManager.default
        guard let attrs = try? fm.attributesOfItem(atPath: logPath),
              let size = attrs[.size] as? NSNumber, size.intValue > 5_000_000 else { return }
        let old = logPath + ".1"
        try? fm.removeItem(atPath: old)
        try? fm.moveItem(atPath: logPath, toPath: old)
    }
}

let watcher = Watcher()
watcher.start()
RunLoop.main.run()
