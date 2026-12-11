# folder-opener

Lets the outreach tracker ("California Jumpstart Outreach" artifact) open an account's materials folder in Finder, from the OneDrive copy on this Mac, instead of on the OneDrive website (Alex, 2026-12-11).

## Why two parts

The claude.ai viewer, on the web and in the desktop app, opens only web links. A custom link such as `aofolder:` or `msteams:` is refused with "This link can't be opened here" (the artifact guide says so too). So the tracker links to a web address on this Mac, which the viewer does pass on to the browser (checked from the tracker, 2026-12-11), and two local parts turn it into a Finder window:

1. **`linkd.py`**: a tiny web server on `127.0.0.1:47823`, run by launchd (`com.user.folder-opener.linkd`, kept alive). The link `http://127.0.0.1:47823/folder?p=<path>` makes it run `open "aofolder:<path>"`, then it answers with a page that closes its own tab. It never touches files itself.
2. **`~/Applications/Folder Opener.app`**: a faceless AppleScript app (no Dock icon, no window) that claims the `aofolder` URL scheme and opens the folder in Finder.

`<path>` is relative to the SoftServe OneDrive root, `~/Library/CloudStorage/OneDrive-SoftServe,Inc/`; the tracker takes it from `folders/<slug>.path` (contract: `.claude/references/jumpstart-outreach-tracker.md`, the Account folder row). The "↗" beside "Open" is the OneDrive web link (`.url`), for a Mac without the helper and for the phone.

Teams links don't need this: they are Microsoft's https chat links (`https://teams.microsoft.com/l/chat/0/0?users=<address>`), which Teams hands to the desktop app, or to the phone app.

## What it refuses

- A request whose `Host` isn't `127.0.0.1:47823` or `localhost:47823` (DNS rebinding).
- A request a web page makes in the background (an image, a script, a fetch): only a page opened as a page (`Sec-Fetch-Dest: document`) gets through.
- A path that is empty, absolute, contains `..` or a control character. Folder Opener checks again and opens only an existing folder under the OneDrive root.

So a web page can at most open a Finder window on one of those folders, and only as a page the user opens.

## Setup

Run once per Mac, and again after editing either script:

```bash
bash automations/folder-opener/setup.sh
```

It rebuilds Folder Opener only when the app is missing or `opener.applescript` is newer (so its file-access grant survives re-runs), copies `linkd.py` to `~/Library/Application Support/AO-Personal-OS/folder-opener/` (launchd jobs may not read `~/Documents` without a privacy grant), writes and loads the launch agent, and checks that `http://127.0.0.1:47823/ping` answers. Installed on KN7X2Y65NX (2026-12-11); not yet on the MacBook Air.

## First use

- macOS may ask once whether Folder Opener may access files in OneDrive: allow it.
- The first Teams link asks whether to open Microsoft Teams: tick "Always allow".

## Troubleshooting

Every request leaves a line in `~/Library/Logs/folder-opener.log`: `linkd folder <path>` or `linkd refused (…)` from the helper, then `opened <folder>` or `ignored (why): …` from Folder Opener. The helper's own errors go to `~/Library/Logs/folder-opener-linkd.err`.

- The tab says it can't connect: the helper isn't running. `launchctl print gui/$(id -u)/com.user.folder-opener.linkd`, or re-run `setup.sh`.
- The helper logged the folder but Folder Opener logged nothing: Folder Opener isn't registered for `aofolder:` (re-run `setup.sh`, then check with `open "aofolder:Projects"`).
- "no such folder": OneDrive hasn't synced that folder to this Mac, or `folders/<slug>.path` is stale.
