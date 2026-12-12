# Document rendering & visual QA on Alex's Macs

How to render `.pptx`/`.docx` to images for visual QA on Alex's two Macs. Pointed from root
`CLAUDE.md` — read this BEFORE rendering or QA-ing any deck/doc. Findings are machine-specific
and dated; check which Mac you are on first (`scutil --get ComputerName`). Rewritten to current
truth 2026-10-22 (PowerPoint export now works on KN7X2Y65NX too); the section on PDFs a script
builds was added 2026-12-12.

## Which path to use

| Machine | Best path | Fallback |
|---|---|---|
| **Alex's MacBook Air** (`Alexs-MacBook-Air.local`) | **PowerPoint → PDF → PyMuPDF** (true fonts, template backgrounds) — works since PowerPoint was activated 2026-09-26 | QuickLook (geometry only) |
| **`KN7X2Y65NX`** | **PowerPoint → PDF → `pdftoppm`** (true fonts) — worked for every export on 2026-10-22 (a 14-slide reference deck, three one-slide summaries, eight builds of a 13-slide deck with an embedded video), even with Alex's own decks open in PowerPoint | QuickLook per-slide trick (below), if the export writes no PDF |

Tool inventory: MacBook Air — no soffice, no poppler (`pdftoppm`), no Homebrew, system `python3` is
3.9 (so the pptx skill's `validate.py`, which needs ≥ 3.10, does not run; a clean PowerPoint open +
export is the practical validation). KN7X2Y65NX — Homebrew `pdftoppm` (poppler) rasterises the PDF
(`pdftoppm -r 80 -png deck.pdf out`), and system `python3` (3.14) runs the pptx skill's `validate.py`;
no PyMuPDF in the system Python. soffice is installed but `--convert-to` produces nothing (verified
09-07/09/11: hangs or exits 255 with an empty outdir) — don't spend attempts on it.

## PowerPoint export (the accurate path)

**Precondition: PowerPoint must be activated.** An unactivated install opens decks in **View Only**
("Activate Microsoft 365 to Create and Edit" banner), and then every AppleScript save/export fails
with **-9074** — that was the whole cause of the 2026-09-26 failures, and is the first thing to check
wherever -9074 appears. Activation is Alex's sign-in; never type credentials — ask him.

Working recipe (≈ 6–10 s for a 26-slide deck):
1. `cp deck.pptx ~/Library/Containers/com.microsoft.Powerpoint/Data/Documents/qa/<unique>.pptx`
   (PowerPoint is sandboxed; its own container is always readable/writable).
2. `open -a "Microsoft PowerPoint" <that file>` — **never** AppleScript `open`: it hangs and then
   blocks every later Apple Event until PowerPoint is restarted.
3. **Look for the repair prompt before trusting that the deck is open.** PowerPoint lists a
   presentation in `get name of presentations` even while its "PowerPoint found a problem with
   content in <file>" prompt is up. The prompt is modal: it swallows later `open` requests and
   makes the export in step 4 return with no error and no file. Find it through System Events
   (`windows whose subrole is "AXDialog"` of process "Microsoft PowerPoint", whose first static text
   names the file) and click Cancel on your own file's prompt only; count the name as open after
   three quiet checks. A deck that raises the prompt is damaged: that is a finding about the
   build, never something to work around (2026-12-09: every deck the Oracle pack builder had made
   shared one speaker-notes page between two slides, and QuickLook had drawn them all without
   complaint).
4. `tell application "Microsoft PowerPoint" to save presentation "<name>" in (POSIX file "<out.pdf>") as save as PDF`
   (wrap in `with timeout of 270 seconds`; guard the call with `perl -e 'alarm N; exec @ARGV'`).
   Then check that the PDF exists and is non-empty. A call that returns with no error and no file
   means a prompt is up (step 3), as on KN7X2Y65NX on 2026-10-02 and 2026-12-09; QuickLook plus
   the builder's fit report is the fallback only when PowerPoint itself cannot be used.
5. `close presentation "<name>" saving no` — close by name. `repeat with p in presentations … close p`
   fails with -2763; a variable named `out` collides with PowerPoint's dictionary (-10003).
6. Rasterise with PyMuPDF (`pip install pymupdf` into a scratchpad venv): `page.get_pixmap(dpi=110)`
   → 2934 × 1650 px for the 2×-scale GigaCloud template.
Ready scripts: `plugins/oracle-packs/skills/build/deck/tools/pp_open_test.sh` in the
Oracle-Packaging-Skills repo does steps 1 to 5 with the prompt check and prints `OPENS-CLEAN` or
`NEEDS-REPAIR` (`pp_open_test.sh <deck.pptx> [<out.pdf>]`); it works on its own copy and closes only
that. `context/areas/gigacloud/docs/margin-deck/toolchain/results-deck/pp_render.sh` adds per-slide
PNGs and contact sheets (`PY=<venv python with pymupdf+pillow>`) but has no prompt check.

**Exact text widths come from the same export.** When a layout decision depends on whether a label fits on one line (chip
heights, table rows) and the brand font is not installed as a file (e-Ukraine is only embedded, compressed, in the GigaCloud
template), measure instead of estimating. Build a calibration deck with one no-wrap text box per (text, font, size), export it, and
read each line's bbox width from the PDF with PyMuPDF (`page.get_text('dict')`). Cache the widths as JSON and let the builder
read the cache, falling back to the estimate. PowerPoint wraps about 0.05 in before the measured width reaches the box edge. The
char-count estimate was off by −12 % to +5 % depending on the letters: Latin lowercase is narrow, Cyrillic and capitals wide.
Tools: `context/areas/gigacloud/docs/publication-process-deck/`'s toolchain (`tools/measure_build.py`, `tools/measure_read.py`).

**The PDF export leaves out hidden slides** (`<p:sld show="0">`), so the page numbers shift after each hidden slide and
the hidden slides themselves never get checked. To QA them, build a copy with them unhidden (a build flag,
e.g. `SHOW_HIDDEN=1`) and render that. Then build the deliverable with them hidden and confirm the page
count drops by the number of hidden slides (2026-10-12, the GigaCloud publication deck: 59 slides, 56 PDF pages).

Never close a presentation you didn't open; on a cold launch PowerPoint may show its start gallery
(dismiss with Cancel) or restore Alex's decks.

## QuickLook per-slide trick (geometry-only fallback)

QuickLook renders only slide 1 of a deck, so render slide *N* from a temp copy that contains only
that slide:

1. Read the source zip once. Write a new zip that keeps only the target `<p:sldId …/>` inside
   `<p:sldIdLst>` in `ppt/presentation.xml` and copies every other entry verbatim (`ZIP_STORED`).
   Use a **fresh `ZipInfo` per entry** — passing the source's `ZipInfo` to `writestr` mutates its
   header offset and the next read fails with "Bad CRC-32".
2. Delete `docProps/thumbnail.*` from the temp zip — otherwise QuickLook may serve Office's cached
   cover image instead of your slide.
3. `perl -e 'alarm 60; exec @ARGV' qlmanage -t -s 1600 -o <outdir> <one-slide.pptx>`.
4. Delete the temp file immediately (it is full deck size).
5. Contact sheets: PIL grid, ≤ ~2400 px wide so they stay readable in the Read tool.

**What QuickLook gets wrong — never judge text fit or looks from it:**
- Brand fonts substitute unless installed (e-Ukraine becomes a narrow serif, so overflow is hidden;
  e-Ukraine is much wider — ~0.009 in per pt per character in Bold).
- On the MacBook Air it drops the template's background images entirely (no cloud).
- `<a:highlight>` bands, `round2SameRect` fills and SVG images (`asvg:svgBlip`) render as nothing /
  empty white rectangles; an oversized table `graphicFrame` stretches the table.

## Fonts

- e-Ukraine (GigaCloud template) is embedded in the decks as EOT with MicroType-Express compression
  (`ppt/fonts/*.fntdata`, "LP" magic at byte 34) — not extractable without an MTX decoder; PowerPoint
  renders it from the embedded data, which is why the PowerPoint path is the accurate one.
- SoftServe faces live in `/Library/Fonts/Managed/` on KN7X2Y65NX; installing a face into
  `~/Library/Fonts/` makes QuickLook render it. Tell Alex if you leave fonts installed.
- Manrope, the title font of the hardware AI Jumpstart offering deck (its theme's major font), is installed in
  `~/Library/Fonts/` on KN7X2Y65NX (variable `Manrope[wght].ttf`, Google's font repository, 2026-11-26, Alex's OK); without it
  PowerPoint's PDF export set covers and dividers in a fallback face. PowerPoint loads a new font only after a restart: check
  `osascript -e 'tell application "Microsoft PowerPoint" to get saved of every presentation'` before quitting it.
- Prove text fit with the font file where you have it: PIL `ImageFont.truetype(path, pt).getlength(s)/72`
  = inches; leave ~10 % slack.

## A PDF a script builds (pdf-lib in a page, a headless browser, any generator)

A reader opens it in a viewer we do not choose, so one viewer's picture proves nothing.

- `pdftoppm` and `pdftotext` are poppler, which forgives a broken embedded font and draws the text
  anyway. Apple's viewers (Preview, Quick Look, Mail, an iPhone) show the same text as symbols, and
  the viewer in Chrome and Edge puts another face in its place and can drop letters. (2026-12-12:
  every PDF the Physical AI site built had shown its title that way since its first version, behind
  a check that drew PDFs with poppler alone and passed.)
- Check three things on KN7X2Y65NX: `pdffonts file.pdf` (every font embedded, and its outline type);
  a picture from poppler (`pdftoppm -r 90 -png file.pdf out`); a picture from Apple's engine
  (`qlmanage -t -s 1600 -o <dir> file.pdf`, which writes page one as `<file>.png`; no `timeout` is
  installed, so guard it with `perl -e 'alarm 60; exec @ARGV' qlmanage …`). Compare the two
  pictures: text that differs between them is the fault.
- pdf-lib 1.17.1 with fontkit writes an invalid font program when it subsets a font with PostScript
  (CFF) outlines, an `.otf` or a `.woff` made from one; fonts with TrueType outlines embed
  correctly. For a face that exists only with PostScript outlines, draw the words as vector
  outlines and set the same words under them as invisible text in an embeddable face, so search
  and copy still work.
- The working version: the Physical AI site's `site/assets/js/kitgen.js` (`outline`) and its
  `tools/kits_qa.py`, which fails when the two pictures differ, a font is not embedded or has
  PostScript outlines, or a viewer's parser complains. Its `CLAUDE.md` ("Generated files") holds
  the rule.

## Hand-off default

Deliver the editable file; Alex exports the PDF himself when he needs one.
