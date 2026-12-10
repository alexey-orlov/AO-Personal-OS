# 7 · Account one-pager build and filing

**Build**
- Use the durable kit in OneDrive (`Current offerings/one-pager-build/`), never a scratchpad copy. Run one command per Bash call:
  `python3 "<kit>/build3.py" "<kit>/hw.json" --account "<kit>/accounts/<slug>.json" --account-only --out "<scratch>/<slug>"`
- Use `bio.json` for a bio account.
- Without `--account-only` the build prints the old two-pager, the generic offer page first; only when Alex asks for it.

**Pass or fail**
- A pass needs both:
  - the build prints `PDF: 1 page(s)` (it exits 3 on any other count);
  - its QA line says `account page ends at` 297 mm or less.
- The page stretches to fill its sheet. Never add filler.

**When it overruns**
- Cut words, never type size or margins.
- Look at the build's `…-preview-1.png` and find the rows that wrap onto an extra line.
- Cuts that worked:
  - a one-line headcount row;
  - "Sr" titles;
  - one signal instead of two;
  - a shorter Oracle line;
  - dropping a weak clause.
- Never drop a fact the row depends on. Rebuild after each cut.

**Look before filing**
- Every row reads cold.
- Links show as captions.
- Champions are grey.
- Nothing is cut off.

**File**
- Copy the PDF, under the name the build gives it, to `Current offerings/AI Jumpstart for <offer>/Accounts/<Account>/` ("AI Jumpstart for <offer> - Account one-pager - internal - <Account>.pdf").
- An older two-pager of the account moves to that folder's `_working files/previous/`.
- Sellers get it with the account's tailored customer one-pager (`one-pager-build/brief/DESIGN.md`).

**Provenance**
- Add a kit `PROVENANCE.md` row only for wording from outside the tracker: an account history, a call, Alex's message (e.g. BlackBerry's row, 19 Nov).

**Several accounts**
- Send Alex one contact sheet of every account page, plus one or two full PDFs.

**Keep the research**
- Copy the research and verification JSON to `one-pager-build/research/<slug>/`.
