# SoftServe Ascend OS: the brand source for SoftServe work

SoftServe's brand team keeps its brand system as a Claude Design System artifact,
**"SoftServe Ascend OS"** (slug `a36a333d-da25-4eb7-83bd-a5409ca346f5`,
https://claude.ai/artifact/MBPhbCoE5TeBSsewRAkWW8). It is built from the brand Figma
("Ascend Brand OS.fig") and shared with the whole SoftServe org. Alex made it the brand
source for all new SoftServe work on 2026-12-11. We read it and copy from it. We never
edit it.

Read it with `read_file` (one path per call: it is a colleague's artifact). `project/README.md`
is the overview. The 70 cards in `project/guidelines/*.card.html` hold the rules, for
example `00-type-hierarchy`, `01-chamfer`, `09-motion-video`, `09-tov-*` (voice) and
`10-cobranding-lockup`. `project/tokens/*.css` and `project/tokens.json` hold the values.
`project/ascend-os-inventory.md` lists everything in it.

## Scope and precedence

It covers every **new** SoftServe-branded thing: HTML pages and artifacts, Claude Design
canvases and Slides artifacts, decks, one-pagers, white papers and videos. It does not cover
Alex's own offers outside SoftServe, GigaCloud work or personal pages.

When rules disagree:
1. **Alex's explicit rules win** on composition, wording, clarity and what a page shows.
   They live in `CLAUDE.md`, `slide-design.md`, `client-documents.md`,
   `technical-posters.md` and `interactive-demo-playbook.md`.
2. **Ascend OS** wins on everything brand: colours, type and its roles, letter case,
   shapes, components, icons, imagery, logo and co-branding, motion.
3. **Older measured notes** apply only to the existing work built on them, and to the parts
   of a pptx inherited from the master template. These are `SS26-THEME.md` (measured on
   softserveinc.com), the deck kit's template measurements and the packaging skills'
   `brand-tokens.md`.

**Existing work stays as it is until Alex aligns it, item by item** (Alex, 2026-12-11). This
covers the Oracle mini-site, the OneDrive build kits (deck, one-pager, video, team-sync page,
discovery), the Oracle packaging skills and everything already delivered. A new episode of an
existing series (the `usecase-video` films) keeps its series template. Aligned so far: the
Physical AI site's pages (2026-12-11). The files that site hands out (the one-pagers and slides
it builds, its overview PDFs, the kit files) and its interactive demos keep their earlier look.

## Alex's decisions where our rules differed (2026-12-11)

| Topic | Rule for new work | What it replaces |
|---|---|---|
| Headline case | Azurio display headlines in **Title Case**. Short Replica headlines and sub-heads in **ALL CAPS**. Body in sentence case. Mono labels in ALL CAPS. | "Since the 2026 rebrand the display type is sentence case", in client-documents, SS26-THEME and the deck kit |
| Big figures | **Roboto Mono Light** (Ascend's Stat component), labels in mono caps | Replica Light (both sites, video kit), bold Helvetica (seller one-pager) |
| Voice | **"We" (SoftServe) advise "you"** in copy a customer reads. Material for SoftServe readers stays third person: seller mini-sites such as the Physical AI site, internal one-pagers, account pages. Alex's own offers stay third person. | Third person everywhere; the customer one-pager linter's "we" error |
| Brand font files | Azurio, Replica and Roboto Mono files **may ship in any page or artifact** | The packaging skills' fonts README ("never copy them into an artifact") |
| Blue button | A **blue filled button carries a white label**, as on softserveinc.com, and turns darker under the pointer (blue 125, pressed 150: the token file's "web-team" states). White on blue 100 is 4.05:1, so the label stays bold and at least 14 px (Alex, 2026-12-11, on the Physical AI site's hero button) | Ascend's accent button: a black label, lighter (blue 75) on hover |

## Brand rules from Ascend, applied by default

- **Colour.** Black anchors the system. Two primaries: Lviv Blue (`#1485C4`, 75 `#459FDD`,
  50 `#C1DFF4`, tint `#F4F9FD`, 125 `#0E5E8B`) and Austin Orange (`#F46A4A`, 75 `#FE8D6B`,
  50 `#FFCEC0`, tint `#FFF7F5`, 125 `#C94E31`). The neutral ramp is blue-tinted
  (`#26292B` 600 → `#F7F9FA` 10). Use large fields of black, white and neutral with one
  brand accent. No rainbow palettes, no purple or blue tech gradients. Hard-coded hexes use
  these values, not the EMEA template's one-step-off ones (`1485C3`, `F36949`, `26282B`,
  `C1DFF3`). The exception is a pptx element that takes its colour from the master's theme.
- **Type.** Azurio 400 for display, Replica LL TT 400/700 for headlines and text, Roboto
  Mono 300/400/700 for numbers, labels and captions. Fallbacks: Times New Roman or Georgia,
  Helvetica Neue or Arial. Use the scale and leading tokens as set, and never change
  leading or tracking. Ascend's README says 1.3 body leading while its CSS says 1.5:
  follow the CSS (`--lh-body`).
- **Shapes.** Corners are cut at 45°, 4 / 8 / 10 px, via `clip-path`. They are never
  rounded; only true dots are round. A chamfered element's border is a ring clip
  (`--clip-chamfer-ring-*`), never a box-shadow. Cards are white or `#26292B`, with a
  restrained neutral shadow and never a coloured glow.
- **Components.** Buttons are Replica bold caps: primary black, accent blue with a white
  label (Alex's decision above; Ascend's own accent has a black one), warm orange with a
  black label, secondary outlined. Tags are mono caps. Card titles
  are Replica bold caps. Ascend's composition still yields to Alex's rule 1 (for example,
  no heavy black CTA banners on slides).
- **Gradients.** Only "Fade to White", "Fade to Soft Tint", and vertical blue or orange hero
  backdrops behind imagery.
- **Icons.** Official SVGs only. Small UI icons (`assets/icons/`, `assets/icons-small/`)
  are black on white or on a brand colour, never recoloured and never on a dark ground.
  Large illustrative icons (`assets/icons-illustrative/`) mark key figures only, in black or
  one brand colour. No emoji and no unicode-as-icon.
- **Imagery.** `assets/imagery/` holds about 300 brand pictures. Tier 1 is heroes (backlit
  silhouettes on blue or orange gradients). Tier 2 is 17 industry verticals (automotive,
  devices, energy, manufacturing, robotics and more). Tier 3 is everyday. CGI covers AI,
  data and cloud. Prefer them to stock where a picture of the category serves. A customer's
  own product photos still come from the customer's site (the tailoring rules).
- **Logo and co-branding.** The wordmark is the primary lockup and the monogram star the
  hero mark. A co-brand lockup is horizontal on one baseline, with equal visual weight. The
  brand that leads the story goes first, split by the 25° gradient divider (black on light,
  white on dark).
- **UI motion.** `cubic-bezier(0.2,0,0,1)`, about 220 ms. On hover, arrows slide, cards lift
  3 px and buttons darken; a press nudges 1 px down. No bounce, no endless loops.
- **Video and animation** (new series only; `guidelines/09-motion-video.card.html`). One
  curve, `cubic-bezier(.333,0,.667,1)`, with opacity always linear. Entrances take 720 ms
  and exits 400 ms. Moves are vertical only (enter from +242 px, exit to −151 px), with no
  scale, rotation or stagger. Text moves as one block. A scene holds at least 1.5 s, or
  0.4 s per 5 words.
- **Voice.** Short, confident sentences, no hedging; lead with why it matters and close on
  the outcome. Our de-AI rules still hold, so no em dashes in copy, though Ascend's own
  sample copy uses them.

## How to use it, by kind of work

- **Claude Design canvas or Slides artifact**: name "SoftServe Ascend OS" as the design
  system; the type installs its tokens and real components. It is not marked as the org
  default, so it must be named. Its 2026 corporate deck template is in
  `project/templates/corporate-deck/` and `project/slides/`.
- **HTML page or artifact published from Claude Code**: start from Alex's private starter
  artifact **"SoftServe page starter (Ascend OS)"** (slug
  `10461556-481b-4a4e-99ec-074bf8992741`). Its `index.html` links `ascend/styles.css` and
  shows every token and component in use. For a new page, publish `index.html`, then
  `copy_file` from the Ascend slug, at most 6 files a call, keeping each subpath under
  `ascend/`:
  - `project/styles.css`
  - `project/tokens/{fonts,colors,typography,spacing,base}.css`
  - `project/components/core/core.css`
  - the 7 files in `project/assets/fonts/`
  - each logo, icon or picture the page shows

  Classes: `.ss-btn--primary|accent|warm|secondary`, `.ss-card`, `.ss-tag`, `.ss-stat`,
  `.ss-field` with `.ss-input-shell`, `.ss-display`, `.ss-headline`, `.ss-subheader`,
  `.ss-body`, `.ss-label`. Checked 2026-12-11: `copy_file` from this colleague's artifact
  into Alex's own works, and all 7 webfonts load in the page. `read_file` with `paths` on
  the destination brings the files to disk for a local render. A copy is a snapshot:
  re-copy when Ascend changes (`project/design-system.json`, `lastChange`).
- **pptx decks**: build on the master as the deck kit says (`softserve-deck-kit.md`). Titles
  are Azurio in Title Case: keep the `cap="none"` + `+mj-lt` override and type the words in
  Title Case. Short headline labels may be Replica caps. Hard-coded colours use Ascend
  hexes.
- **HTML one-pagers, white papers, PDFs**: Ascend tokens and fonts. Reference layouts are
  in `project/one-pager/` (A4 co-branded) and `project/whitepaper/`.
- **Videos**: a new series follows the motion card above. The existing `usecase-video`
  series keeps its template.

## Aligning existing work (learned on the Physical AI site, 2026-12-11)

- **Say the size first, and keep to the thing itself.** Aligning a piece is a restyle of what
  it shows: colour, type, letter case, shapes, logo, buttons. Its structure, copy and pictures
  stay. Before building, tell Alex in one line how much will change. The scope is the piece
  itself (a site's pages); what it hands out (generated files, PDFs, decks) and its demos stay
  as they are unless he names them (Alex, 2026-12-11: "I did not expect that to be a complete
  overhaul", then "just the website itself").
- **Copy the token file unchanged and point the page's own variables at it.** Ascend's token
  names can clash with a page's variables, so its file loads first and is never edited.
- **Type is one table.** Every text class gets one role (the site has 24, in its
  `tools/type_roles.json`). A script builds the type stylesheet from the table, a lint fails
  on a type declaration anywhere else, and an audit measures every rendered text against its
  role. Letter case belongs to the role: a script sets Title Case on headlines and on names
  that stand alone, and the data keeps sentence case.
- **Pilot, review, then the rest.** Restyle two pages, have them read by fresh reviewers, then
  do the others, then measure every page, state and option.
- **Legibility on a shared screen comes before the system's sizes.** Keep labels at 12 px or
  more, light weights only at large sizes, and contrast at AA. List every departure, with its
  reason, in a table in the work's own handbook (the site: `docs/START-HERE.md`, "Deviations
  from Ascend OS") and change the table with the code.
- **Pictures that identify an industry or a product stay real photographs.** Ascend's imagery
  is for a band that shows no product.
- **Traps met.**
  - A cut corner (`clip-path`) hides an outside focus ring and any shadow: draw the ring
    inside, and separate cards with the grey step instead of a shadow.
  - A card file read from the artifact can arrive with its `<style>` block stripped: read the
    token and component CSS for the values, not the card.
  - Roboto Mono gives a decimal point a full cell: set it in its own narrower span.
  - The system's header is taller, which costs first-screen height on a short laptop.
  - A restyled header is wider. Set each width where the layout switches (menu to button,
    wider margins) where the contents fit, and measure one pixel each side of it: on the site
    the header ran out of the window between two of the six standard sizes.
  - Ascend contradicts itself in two places. On icons on a dark ground one rule says never,
    while its README allows a white icon through an invert filter: white on dark is fine. On
    body leading follow the CSS (above).

## Where existing work differs from Ascend (left as is, Alex decides per item)

| Item | Differs in |
|---|---|
| Oracle mini-site (SS26 theme); the files the Physical AI site hands out and its interactive demos | Sentence-case headlines, Replica Light figures, no shadows, 12 px plate cut, orange once per page |
| Deck kit, `deck-build`, packaging `brand-tokens.md` | Template hexes (`1485C3`, `F36949`, `26282B`), true greys, pills on chips and badges |
| Seller one-pager (`one-pager-build/build.py`, packaging one-pager template) | Helvetica only, rounded corners, bold Helvetica figures, widely tracked eyebrows |
| Customer one-pager (`build_customer.py`) | Its linter flags "we" as an error |
| `usecase-video` player | Spring and expo easing, wipe and zoom transitions, camera drift, a blue radial glow |
| Team-sync page | Inter and Inter Tight, uppercase titles, rounded panels, shadows |
| Oracle-Packaging-Skills references | Third person throughout, the fonts README's "never copy", sentence case |
