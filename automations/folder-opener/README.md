# folder-opener

Opens `aofolder:<path>` links in Finder. The outreach tracker ("California Jumpstart Outreach" artifact) links each account's materials folder this way, so a click opens the local OneDrive folder instead of the OneDrive website (Alex, 2026-12-11).

## How it works

- `~/Applications/Folder Opener.app` is a faceless AppleScript app (`LSUIElement`: no Dock icon, no window) that claims the `aofolder` URL scheme.
- `<path>` is percent-encoded and relative to the SoftServe OneDrive root, `~/Library/CloudStorage/OneDrive-SoftServe,Inc/`. The tracker builds it from `folders/<slug>.path` (contract: `.claude/references/jumpstart-outreach-tracker.md`, the Account folder row).
- Only an existing folder under that root opens. A path that is empty, absolute, or contains `..` is ignored, so a web page can do no more with the scheme than open a Finder window on one of those folders.
- Every link handled leaves one line in `~/Library/Logs/folder-opener.log` ("opened …" or "ignored (why): …").

## Setup

Run once per Mac, and again after editing `opener.applescript`:

```bash
automations/folder-opener/setup.sh
```

It compiles the app, sets its bundle id (`com.ao-personal-os.folder-opener`), the URL scheme and `LSUIElement`, signs it ad hoc and registers it with LaunchServices. Not yet run on the MacBook Air.

## First use

- The browser asks once whether to open "Folder Opener" for this site: allow it, and tick "Always allow".
- macOS may ask once whether Folder Opener may access files in OneDrive: allow it. Until then the click does nothing and the log stays empty.

## Troubleshooting

- A click does nothing: check the log. No line at all means the link never reached the app (re-run `setup.sh`, then check with `open "aofolder:Projects"`). "no such folder" means OneDrive hasn't synced the folder to this Mac or `folders/<slug>.path` is stale.
- The tracker shows "Open ↗" (the web link) instead of "Open": the account has no `.path`, only a `.url`.
