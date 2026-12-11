#!/usr/bin/env python3
"""Local link helper for the outreach tracker, on 127.0.0.1 only.

The claude.ai artifact viewer (web and desktop app) opens only web links, so
the tracker's Folder and Teams links point here, and this helper hands them to
macOS:

  /folder?p=<path under the SoftServe OneDrive root>
      -> open "aofolder:<path>", answered by ~/Applications/Folder Opener.app,
         which checks the path again and opens the folder in Finder
  /teams?u=<email>
      -> open "msteams:/l/chat/0/0?users=<email>" in the Teams desktop app
  /ping
      -> "ok", for setup.sh's check

It answers with a page that closes its own tab. It never touches files itself.
Each request handled leaves one line in ~/Library/Logs/folder-opener.log.
"""
import html
import os
import re
import subprocess
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlsplit

PORT = int(os.environ.get("AO_LINKD_PORT", "47823"))
HOSTS = {"127.0.0.1:%d" % PORT, "localhost:%d" % PORT}
LOG = os.path.expanduser("~/Library/Logs/folder-opener.log")
EMAIL = re.compile(r"^[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
CONTROL = re.compile(r"[\x00-\x1f\x7f]")

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>
<style>body{{font:16px/1.5 -apple-system,system-ui,sans-serif;margin:3rem;color:#222}}</style>
</head><body><p>{text}</p><p style="color:#777">This tab closes itself; if it stays, close it.</p>
<script>setTimeout(function(){{window.close()}},400)</script></body></html>"""


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write("%s linkd %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg))
    except OSError:
        pass


def hand_to_macos(url):
    """Run /usr/bin/open on a URL; True when macOS accepted it."""
    try:
        r = subprocess.run(["/usr/bin/open", url], capture_output=True, timeout=15)
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


class Handler(BaseHTTPRequestHandler):
    server_version = "ao-linkd"

    def log_message(self, *args):  # no default stderr line per request
        pass

    def reply(self, code, title, text):
        body = PAGE.format(title=html.escape(title), text=html.escape(text)).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # Only a page opened on this machine's own address: a host other than
        # 127.0.0.1/localhost (DNS rebinding) or a request a web page makes in
        # the background (an image, a script, a fetch) is refused.
        if self.headers.get("Host", "") not in HOSTS:
            log("refused (host %r)" % self.headers.get("Host", ""))
            return self.reply(403, "Refused", "Refused: unexpected host.")
        dest = self.headers.get("Sec-Fetch-Dest")
        if dest is not None and dest != "document":
            log("refused (Sec-Fetch-Dest %r): %s" % (dest, self.path))
            return self.reply(403, "Refused", "Refused: these links open only as a page.")

        parts = urlsplit(self.path)
        query = parse_qs(parts.query)

        if parts.path == "/ping":
            return self.reply(200, "ok", "ok")

        if parts.path == "/folder":
            rel = (query.get("p") or [""])[0].strip()
            if not rel or rel.startswith("/") or ".." in rel or CONTROL.search(rel):
                log("refused (bad folder path): %r" % rel)
                return self.reply(400, "Not opened", "This folder link is not valid.")
            target = "aofolder:" + "/".join(quote(seg, safe="") for seg in rel.split("/"))
            if not hand_to_macos(target):
                log("failed (open %s)" % target)
                return self.reply(500, "Not opened", "macOS did not open the folder: is Folder Opener set up on this Mac?")
            log("folder %s" % rel)
            name = rel.rstrip("/").split("/")[-1]
            return self.reply(200, name, "Opening %s in Finder." % name)

        if parts.path == "/teams":
            who = (query.get("u") or [""])[0].strip()
            if not EMAIL.match(who):
                log("refused (bad Teams address): %r" % who)
                return self.reply(400, "Not opened", "This Teams link is not valid.")
            target = "msteams:/l/chat/0/0?users=" + quote(who, safe="@")
            if not hand_to_macos(target):
                log("failed (open %s)" % target)
                return self.reply(500, "Not opened", "macOS did not open Teams: is the Teams app installed?")
            log("teams %s" % who)
            return self.reply(200, "Teams", "Opening a Teams chat with %s." % who)

        return self.reply(404, "Not found", "Unknown link.")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    log("listening on 127.0.0.1:%d" % PORT)
    server.serve_forever()


if __name__ == "__main__":
    main()
