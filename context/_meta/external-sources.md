# External source roots — registry

Where an area's **source files live _outside_ this repo** — local disk, Google Drive, OneDrive/SharePoint, etc. The repo holds the distilled wiki (`context/areas/<area>/`) plus only the materials Alex explicitly commits to an area's `docs/`. Bulk, binary, or private source files (decks, spreadsheets, PDFs, screenshots, recordings) stay in their external home and are pointed to from here — one uniform place, whatever the storage backend.

**Why this exists:** so any agent working an area knows where to read its raw materials, and so the convention stays the same as new areas point to different backends. In-repo committed materials are NOT tracked here — those live in the area's `docs/`.

## How agents use this
- Working an area? Read `index.md` → the area `README.md`, then check here for an external root and read from there when you need source files. The area README also carries a one-line `_source files:` pointer back to its entry.
- A `local` root resolves **only on the machine(s) named in Machine scope**. This repo syncs across devices; local paths do **not**. On any other machine — or a cloud/CI sandbox — treat the files as absent; don't assume the path exists. Check before reading.
- `gdrive` / `onedrive` roots are reachable through their connected MCP (Google Drive / `ms365`) when those tools are available in the session: the URL is for Alex to click, the id/path is what tools resolve.

## How to add an entry (the universal approach)
When Alex says *"files for area X live at \<path or URL\>"*:
1. Add a row to the **Registry** table.
2. Add a detail block under **Entries** using the schema fields.
3. If X is a wiki area, add/refresh the one-line `_source files:` pointer in `context/areas/X/README.md`'s header (the `context-update` skill preserves it on rewrite).

Keep entries at **root + a contents gloss** — map top folders to wiki subprojects where useful; do **not** enumerate every file (that rots). 

**Schema fields** — `Type` · `Location` · `Machine scope` · `Backed up` · `Contents` · `Added`:
- **Type:** `local` | `gdrive` | `onedrive` | `git` (a separate repository: a local checkout plus its remote) (extensible — add a backend when first needed).
- **Location:** absolute path for `local` (use the `~`-relative form as canonical so it survives a username change); share URL for cloud, with the drive/item id when a tool will resolve it.
- **Machine scope:** `local` only — the ComputerName(s) where the path resolves (the id git-autosync commits as). `-` for cloud.
- **Backed up:** cloud-sync status / durability of the root.
- **Contents:** top folder → wiki home mapping, one line.
- **Added:** YYYY-MM-DD.

Cloud `Location` examples for when they arrive — gdrive: `https://drive.google.com/drive/folders/<id>` · onedrive: `https://<tenant>-my.sharepoint.com/.../<area>` (note the drive item id alongside).

## Registry

| Area | Type | Location | Machine scope | Added |
|---|---|---|---|---|
| [softserve](../areas/softserve/README.md) | local + onedrive | `~/Library/CloudStorage/OneDrive-SoftServe,Inc` | this Mac (`KN7X2Y65NX`); OneDrive-synced, also via `ms365` MCP | 2026-06-16 (moved to OneDrive 2026-07-21) |
| [civitta](../areas/civitta/README.md) (+ the Laba/PrivatBank course decks) | gdrive | Teaching-materials folder `1N6zCtx5VWja5vtT89seShWrOcsi1azK-`; GBSW 2026 folder `18Hx32ZlQpab6UGwpbr1WjBStkKbNclMa` | - (Google Drive MCP) | 2026-09-07 |
| [softserve](../areas/softserve/README.md) → [oracle-packs](../areas/softserve/oracle-packs.md) (the mini-site) | git | `~/Documents/GitHub/Oracle-Solutions-Site` · private GitHub `alexey-orlov/Oracle-Solutions-Site` | checkout on this Mac (`KN7X2Y65NX`); GitHub from any machine with Alex's credentials | 2026-09-23 |
| [softserve](../areas/softserve/README.md) → [physical-ai-site](../areas/softserve/physical-ai-site.md) (the seller mini-site) | local | `~/Documents/GitHub/Physical-AI-Site` (not a git repository yet) | this Mac (`KN7X2Y65NX`) | 2026-12-09 |
| [gigacloud](../areas/gigacloud/README.md) | local | `~/Desktop/GigaCloud/` (MacBook Air, current) · `~/Downloads` (KN7X2Y65NX, older set) | Alex's MacBook Air + `KN7X2Y65NX` | 2026-09-26 |
| [gigacloud](../areas/gigacloud/README.md) → [crm-quotes](../areas/gigacloud/crm-quotes.md) | gdrive | Folder `_GigaCloud/Calls` `1xUlReQi7Gwqp-vZpWzHxOhyuHnL5osra` (inside `_GigaCloud` `1n_3dQl6Buba3ho3v0Zb7XqRlB3EUTeQE`) | - (Google Drive MCP) | 2026-11-30 |
| [relocation](../areas/relocation/README.md) | gdrive | Google Sheet "Relocation planning" `1PH4mTSafR9xAh68KjNQogvMtVsCH_WXsMdfq04Swwvs` | - (Google Drive MCP; link-shared) | 2026-11-07 |
| [relocation](../areas/relocation/README.md) (monthly spending sources) | local | `~/Documents/Budget` | this Mac (`KN7X2Y65NX`) | 2026-11-30 |

## Entries

### softserve — `~/Library/CloudStorage/OneDrive-SoftServe,Inc` (OneDrive root)
- **Type:** `local + onedrive` — the **SoftServe-tenant OneDrive**. The *entire* OneDrive is SoftServe context; treat the **root as the master directory for all SoftServe local files**. Synced to disk on this Mac AND reachable via the `ms365` MCP off-machine.
- **Location (local, primary):** `~/Library/CloudStorage/OneDrive-SoftServe,Inc` (resolves to `/Users/olekorlov/Library/CloudStorage/OneDrive-SoftServe,Inc` on this Mac). Convenience symlink alias: `~/OneDrive - SoftServe, Inc` → the same folder.
- **Off-machine access:** reachable through the `ms365` MCP (Microsoft Graph / OneDrive, SoftServe tenant) — so unlike the old iCloud-Documents path, cloud routines and other devices CAN read these files (resolve items by path or `search-onedrive-files`). The `ms365` server must be authenticated first (`/mcp` or `claude mcp`); it is **not** logged in by default.
- **Machine scope:** the local path resolves on this Mac (ComputerName `KN7X2Y65NX`) and any device with this OneDrive account mounted; the `ms365` route is machine-independent.
- **Gotcha — a file Alex just dropped into OneDrive can be a partial upload:** it shows its full size in `ls` but is a truncated zip (no central directory → `zipfile`/`unzip` fail). Check `~/Downloads/` for the complete original before assuming corruption (2026-09-02: `Presales/Toyota Oracle.pptx` was 133 MB truncated on OneDrive vs the intact 270 MB copy in Downloads). `zip -FF` repair is slow and unnecessary when the Downloads copy exists.
- **Backed up:** yes — OneDrive cloud sync (SoftServe tenant). Not committed to this repo.
- **Contents** (top folder → wiki home):
  - `Projects/Oracle/` → [oracle](../areas/softserve/oracle.md) — the partnership working set. **Reorganized ~2026-09-10 into `Customers/` + `Packs/`** (paths recorded before that date are stale):
    - `Projects/Oracle/Customers/<name>/` — per-customer working sets: `Belron/`, `Bosch/`, `DHL/` (the `UC #6 DHL Client Compass` SoW), `KPN/`, `NATO/` (→ [oracle-defense](../areas/softserve/oracle-defense.md) — `FreeTech_UseCases_OnePager.pptx`, the two NVIDIA Nemotron decks from Karsten's 2026-08-28 thread (`NVIDIA Nemotron - Master Deck.pdf`, `NVIDIA Agent Toolkit - Customer Deck.pdf`), the NATO adaptation xlsx + brief html of 2026-09-06, and the map decks `NATO AI usecase map*.pptx` — `_upd.pptx` is **Alex's hand-edited working copy**, read it before matching anything to the deck — plus the review deck `NATO AI usecase map - pipeline cases (review) 2026-09-11.pptx` with its two previews `… - slide 1 map.png` / `… - slide 2 pipeline.png`, delivered 2026-09-11), `NHS/`, `RiyahdAir/`, `Sky EV/` (→ [oracle-packs](../areas/softserve/oracle-packs.md) — the EVOS Connect source zip of 2026-09-17: scope doc v1, KPI framework, requirements, Q&A, BOM; basis of the Fleet route optimization pack, 2026-09-28), `SBG/` (→ [sbg-poc](../areas/softserve/sbg-poc.md) — the `UC #5.1 …` SOW + the `SBG_AI-Q_PoC_WBS_…` workbook). `AIDP/` still sits at the `Projects/Oracle/` root.
    - `Projects/Oracle/Packs/` → [oracle-packs](../areas/softserve/oracle-packs.md) — the productization stream: `Oracle packages.xlsx` (the packaging tracker), `Workforce optimization package/`, `Large Document Extraction and review package/`, `Account Insights/` (the AI Signal-Impact Engine one-pager), `AI Lakehouse quick start/`, and `Use case maps/` (the **productization pipeline spreadsheet** `SoftServe-NVIDIA-Productization Use cases-Pipeline…xlsx` + the **agentic pattern taxonomy** `AI workflow patterns - AIDP-NVIDIA-OracleAI mapping.xlsx` — v2 tab, red-team report and row-writer prompt added 2026-09-07). Since 2026-09-24 a pack's **final** artifacts are delivered to `Oracle AI & Data Solutions/` (below); this folder keeps the earlier copies, the older one-pagers and decks, and the Repair-or-replace working material.
    - `General/` (GTM deck, partnership-vision drafts, the EMEA Business Alignment deck + its use-case-map v2 copy); `Presentation.pptx`.
  - `Oracle AI & Data Solutions/` (OneDrive **root**) → [oracle-packs](../areas/softserve/oracle-packs.md) — the **final pack artifacts and nothing else**, one folder per pack (`Account Insights/`, `Workforce optimization package/`, `Large Document Extraction and review package/`, `Repair-or-replace decisions/`): the files the mini-site's sales-kit email links to. Working files and drafts never go here; they stay in `~/oracle-packs/<slug>/` (Alex, 2026-09-24). **Sharing gotcha:** SoftServe's tenant allows no *Anyone* link on this OneDrive (sharing API on 2026-09-24: anonymous read links disabled by policy; *People in SoftServe* and *Specific people* links allowed), so no link from here opens for an Oracle seller. Added 2026-09-24.
  - `Projects/Jumpstart/` → [jumpstart-pm](../areas/softserve/jumpstart-pm.md) — the OFFERING-DESIGN working set: ADLC framework, Express SDLC assessment checklist, Conga AI-PM + Agentic-metrics decks, the AI PM Jumpstart / Jumpstart Express / **Light** program outlines (v1 + v2, `.html`/`.pdf`/`.pptx`/`.docx`) + the Light deck-handoff prompt and the Payworks pre-program checklist `.xlsx`, anonymized SDLC status reports, Daxko metrics.
  - `Projects/Jumpstart for scientists/` → [jumpstart-science](../areas/softserve/jumpstart-science.md) — the AI Jumpstart offerings for hardware & embedded and biological R&D: `Current offerings/AI Jumpstart for <offer>/` holds `General/` (offering deck, general customer deck, backup slides, seller one-pager, general videos) and `Accounts/<Account>/` (that account's customer deck `.pptx` + PDF, one-pager PDF, two-pager PDF, `Videos/` with one small MP4 per video), plus `Explainer/`. Everything else (old versions in `previous/`, full-size videos and subtitles, HTML sources, drafts) sits in the folder's own `_working files/`. The build kits (`deck-build/`, `video-build/`, `one-pager-build/`, `discovery-build/`, `team-sync-page/`) sit beside the offerings; colleagues' source decks in `_source materials/`. Layout set 2026-12-04 (Alex): moving files within OneDrive keeps their sharing links (checked on all 47 shared files and 10 short links); the old → new map is in `General/_working files/Folder moves 2026-12-04.tsv`. Also `Outreach/` (status page, stakeholder research) and `Market research/`.
  - `Projects/Physical AI site/` → [physical-ai-site](../areas/softserve/physical-ai-site.md) — the Physical AI mini-site's material outside its repo: `_working files/` (in `plan/` the brief and Alex's review of the first version, both word for word, the site plan, and the second version's redesign plan and specification; the inventory of sales materials per solution in `inventory/`; the kit audit in `kits/`; where each solution fits and where each picture comes from in `content/fit/` and `content/pictures/`; the first version's nine reviews and their decisions in `qa/final/`, the second version's four reviews, the final cold read, the decisions and the fix scripts in `qa/v2/`; the directory portraits in `people/`; media kept off the site in `held-media/`; and `repo-snapshot/`, the archives of the site repo) and `Solution kits/`, the final copies of the sales files that the site's "Open" buttons point to (to be shared with "People in SoftServe"; never a working file). Added 2026-12-09.
  - `Projects/Payworks AIPM Jumpstart/` → [payworks-jumpstart](../areas/softserve/payworks-jumpstart.md) — the Payworks DELIVERY working set: the Session-1 client deck (`AI PM Jumpstart - Session 1 deck - Payworks 2026-08-12.pptx`/`.pdf`), the demo-repo upgrade spec `SPEC-demo-repo-upgrades-2026-08-11.md`, both Team OS demo repos (`SoftServe-Work-OS-main (with mock data)` / `(without mock data)`), and client-supplied material (`payworks-files/` + `.zip`).
  - `Projects/R&D Products strategy/` → area-level (was the old `Strategy/`) — "Strategic options" deck, product-management / product-strategy workshop files, `Workshop/`.
  - `Projects/Conga - AI-powered Product Management/`, `Projects/Meta/` → area-level / misc (Conga enablement materials; screenshots).
  - `Presentation templates/` (OneDrive **root**, NOT under `Projects/` — path corrected 2026-08-20 after a failed lookup) → the SoftServe-brand deck templates; canonical pick: `BEST_TEMPLATE_Oracle SoftServe EMEA Business Alignment July 2026.pptx` (base for the partnership-vision + WfO decks). Agent build kit + stripped 41 KB base: `.claude/references/softserve-deck-kit.md`.
  - `Monthly AI products overviews/` (OneDrive **root**) → area-level — the monthly R&D solutions reviews, incl. Vlad's `Agentic AI for SW _ September 2026.pptx`. Its `AI Solutions review - Sep/` subfolder holds the **"AI Days / AI Solutions Playbook · September 2026"** master deck `SoftServe AI Repeatable IP-Based Customer Stories.pptx` (450 MB — one block per solution) plus Alex's two section blocks: `Oracle AI Packages - section slides.pptx` (→ [oracle-packs](../areas/softserve/oracle-packs.md)) and `Agentic OS for Knowledge Workers - block draft 2026-09-11.pptx` (→ [jumpstart-pm](../areas/softserve/jumpstart-pm.md)). Added 2026-09-11.
  - `Productization - General/Demo references/` → [oracle-aidp](../areas/softserve/oracle-aidp.md) — reference kits of other people's demos, one folder per demo (screens + a README that maps them): `2026-09-29 Oracle AIDP Deep Insights demo/` (Qatar Airways) and `2026-10-12 Oracle AIDP Telenor finance demo build/` (WebP screens + `originals/` full-resolution PNG; its text transcription is committed as [docs/2026-10-12_aidp-telenor-demo-screens.md](../areas/softserve/docs/2026-10-12_aidp-telenor-demo-screens.md)). Oracle-confidential, study only. Added 2026-10-12.
  - Other root-level context beyond `Projects/`: `Meetings/`, `Recordings/`, `Hiring/`, `Productization - General/` (`Customer projects.xlsx`), `Attachments/`, Teams / Copilot chat files, `Agentic Engineering.xlsx`.
- **Added:** 2026-06-16 (moved from the now-obsolete `~/Documents/Documents/SoftServe` to this OneDrive root on 2026-07-21)

### civitta — Alex's teaching-materials folder in Google Drive (gdrive root)
- **Type:** `gdrive` — Alex's personal Google Drive, reachable through the Google Drive MCP (`search_files` with `parentId`, `read_file_content`; Google Slides files come back slide-by-slide between `-----` markers). Also the source root for the Laba and PrivatBank course decks, so the [laba](../areas/laba/README.md) area reads from here too.
- **Location:** folder id `1N6zCtx5VWja5vtT89seShWrOcsi1azK-` (`https://drive.google.com/drive/folders/1N6zCtx5VWja5vtT89seShWrOcsi1azK-`).
- **Machine scope:** - (cloud; no local Google Drive sync on this Mac).
- **Backed up:** Google Drive.
- **Contents** (top folder → wiki home):
  - `Civitta GBSW 2026 - Market positioning & value proposition/` (`18Hx32ZlQpab6UGwpbr1WjBStkKbNclMa`) → [gbsw-2026](../areas/civitta/gbsw-2026.md) — the assembled source-slides pack (Google Slides).
  - `Challenger 3.0_Alex Orlov_Product management - startup challenges.pdf` + the Google Slides original "Product managementL startup challenges" (My Drive root, `135ioMdYH261mcX0-y8uNcDAd0Ypvp4-V1kuriPcKObw`) → [civitta](../areas/civitta/README.md) — the EN accelerator deck (used for Challenger AI 2.0 and 3.0).
  - `PB - Контент - Product management/` (`1chWxhfhwb8XTiz8OEebQAeX8vEu5P3n5`) → [laba](../areas/laba/README.md) — PrivatBank corporate PM course 2024-25: `Заняття 1..22` Google Slides, `Product management / Lectures / PDFs/`, `PB PM Course/` (offer, program + homework sheet, lecture outlines).
  - `Laba - Контент - Product management/` (`18kszvy1yCrpTT-qz71nhp7TUqekTWq-_`) → [laba](../areas/laba/README.md) — Laba PM course: `Презентації - Product management/` (`Заняття 1..17` Google Slides 2024 + 2023 `.pptx`), homework and practice folders, content plan xlsx.
  - `Lections structure/`, `Samples/`, `New requests/`, `AOrlov - Product management - Програма курсу` (sheet) — course design working files.
- **Added:** 2026-09-07 (discovered while assembling the GBSW pack; confirm with Alex if a different root is canonical).

### gigacloud — `~/Desktop/GigaCloud/` on Alex's MacBook Air (current) + `~/Downloads` on KN7X2Y65NX
- **Type:** `local` — no cloud sync; Alex carries the working set between Macs by hand.
- **Location (MacBook Air, current since 2026-09-26):** `~/Desktop/GigaCloud/` — `GigaCloud_Product Margin Plan_27-AUG-2026 (1).pptx` (the plan deck, live) · `GigaCloud_Product Margin Results_26-SEP-2026.pptx` (the results deck, **live** — Alex hand-edits it; living-documents rule) · `Юніт.xlsx` (allocation workbook: ФОТ / не-ФОТ by department and person, buckets, step-4 per-component allocation) · `GigaCloud_Product Publication Process_11-OCT-2026 (v2).pptx` (the publication-process deck, **live**; v1 beside it) · `Metadata.json` (the Creatio process that sets the product's «Requires …» flags) · `toolchain/` (the results-deck generator + review reports; `toolchain/plm/` = the publication-process deck generator, its CRM checklist export, screenshots, brief snapshot and review report; local only — contains employee names).
- **Location (KN7X2Y65NX, older set):** `~/Downloads/GigaCloud_Product Margin Plan_27-AUG-2026.pptx` · `~/Downloads/Margin.xlsx` (P&L + catalog) · `~/Downloads/GigaCloud_HR Committee_19-AUG-2026.pptx` (brand template) · `~/Downloads/Олексій фінал.xlsx` (the Products department's FY2026 budget, April 2026 – March 2027, the department sheet of the company workbook «Бюджет Юа 26-27 вар.xlsx») · `~/Downloads/Products department FY2027 budget.xlsx` (the FY2027 draft, January – December 2027: budget, assumptions, FY2026 base).
- **Backed up:** ⚠ no cloud sync. Plan-deck snapshot, `Margin.xlsx`, the template and the name-free parts of both toolchains are committed to [`context/areas/gigacloud/docs/margin-deck/`](../areas/gigacloud/docs/margin-deck/HANDOFF.md). **Never commit** `Юніт.xlsx`, the results deck, its generator or the department budgets — they carry payroll by name and mobilisation status.
- **Contents:** the margin working set → [pricing-unit-economics](../areas/gigacloud/pricing-unit-economics.md); the publication-process working set → [publication-process](../areas/gigacloud/publication-process.md) (handoff: [`docs/publication-process-deck/`](../areas/gigacloud/docs/publication-process-deck/HANDOFF.md)); the department budgets → [product-team-structure](../areas/gigacloud/product-team-structure.md).
- **Added:** 2026-09-26 (publication-process set added 2026-10-11; department budgets 2026-12-08).

### gigacloud — Google Drive `_GigaCloud/Calls` (gdrive)
- **Type:** `gdrive` — Alex's own Google Drive.
- **Location:** https://drive.google.com/drive/folders/1xUlReQi7Gwqp-vZpWzHxOhyuHnL5osra — inside `_GigaCloud` (`1n_3dQl6Buba3ho3v0Zb7XqRlB3EUTeQE`, which also holds `Margin.xlsx`, the 2026-08-27 catalog exports, `Decks/` and `Product Catalogue - context/`).
- **Backed up:** Google Drive.
- **Contents:** the Teams recordings of the Квоти 2.0 walkthroughs (2026-11-18, 2026-11-30; ~500 MB each, download through the browser, too big for the Drive MCP), their AssemblyAI transcripts as Google Docs with speaker names, the requirements doc «Доопрацювання функціоналу квот і продуктового каталогу» v1.0 (.docx) and the backlog sheet «Квоти 2.0 — беклог доопрацювань CRM» → [crm-quotes](../areas/gigacloud/crm-quotes.md) (kit: [docs/quotes-2.0-backlog](../areas/gigacloud/docs/quotes-2.0-backlog/HANDOFF.md)).
- **Added:** 2026-11-30.

### relocation: the "Relocation planning" Google Sheet (gdrive)
- **Type:** `gdrive`, one Google Sheets workbook owned by Alex. Through the Google Drive MCP, `download_file_content` with `exportMimeType` set to the xlsx type returns every tab; `read_file_content` returns only two sample rows per tab, and a `text/csv` export only the first tab. The sheet is link-shared, so one tab also reads as CSV from `…/gviz/tq?tqx=out:csv&gid=<gid>`.
- **Location:** `https://docs.google.com/spreadsheets/d/1PH4mTSafR9xAh68KjNQogvMtVsCH_WXsMdfq04Swwvs/edit`.
- **Machine scope:** - (cloud).
- **Backed up:** Google Drive.
- **Contents:** tab "WC appartment" (gid `2137535785`) → the Walnut Creek rental shortlist that the [rental map](../areas/relocation/docs/walnut-creek-map/README.md) reads live; Alex highlights visited rows yellow and planned visits blue, and ticks a "Starred" checkbox column (column C) · "Cost of living", "Budget scenarios", "Finance calculator", "Travel expenses calculator" → the move budget · "Факт ноябрь 2026" + "Факт ноябрь 2026 (операции)" → November 2026 actuals by Cost of living row, before / after 16.11, summed by formula from the line tab (2026-11-30) · "Timeline", "General timeline" → move timing. ⛔ The same workbook holds the visa/NVC checklist, immunization and medication lists, employment history and family-support tabs: personal records. Read only what a task needs, and never copy their contents into the repo.
- **Added:** 2026-11-07.

### relocation: `~/Documents/Budget` (monthly spending sources, local)
- **Type:** `local`, a plain folder Alex fills for each month's spending reconciliation.
- **Location:** `~/Documents/Budget`.
- **Machine scope:** this Mac (`KN7X2Y65NX`).
- **Backed up:** not known; treat it as this Mac only.
- **Contents:** monobank statement PDFs (Alex's UAH and USD cards, Anna's USD card), Bank of America app screenshots, Target and Costco receipts · `_reconcile-2026-11/` → the kit that built the November actuals tabs in "Relocation planning" (statement parser with a balance-chain check, the categorised line list, the build and sheet-writing scripts). ⛔ The statements carry tax IDs, passport data and addresses: read only what a task needs, and never copy them or their line items into the repo.
- **Added:** 2026-11-30.

### softserve / oracle-packs: `~/Documents/GitHub/Oracle-Solutions-Site` (the mini-site's own repository)
- **Type:** `git`, a private GitHub repository with a local checkout. It holds the Oracle AI & Data Solutions mini-site since 2026-09-23, when the site moved out of this repo; `outputs/oracle-solutions-site/` here now holds only a `MOVED.md`.
- **Location:** `~/Documents/GitHub/Oracle-Solutions-Site`; remote `https://github.com/alexey-orlov/Oracle-Solutions-Site` (private).
- **Machine scope:** the checkout resolves on this Mac (`KN7X2Y65NX`). Other devices clone it; the MacBook Air, which owns the walkthroughs, still needs to. Cloud routines have no access unless given a GitHub token.
- **Backed up:** GitHub. On this Mac, git-autosync commits and pushes it through its own agent, `com.user.gitautosync.Oracle-Solutions-Site`.
- **Contents:** `site/` (the published site) · `tools/check-grammar.js` (the site's checker and gate) · `docs/`, the site's own records, starting at `docs/START-HERE.md` · `site.manifest.json`, the site's description of itself, read by the `oracle-packs-web` plugin → [oracle-packs](../areas/softserve/oracle-packs.md), section "The customer-facing mini-site".
- **Added:** 2026-09-23.

### softserve / physical-ai-site: `~/Documents/GitHub/Physical-AI-Site` (the seller mini-site's own folder)
- **Type:** `local`, a plain folder: not a git repository yet (starting one, and where it is pushed, is Alex's call). It holds SoftServe R&D's Physical AI mini-site for sellers, built 2026-12-08/09.
- **Location:** `~/Documents/GitHub/Physical-AI-Site`. Hosted copy of `site/`: the private Claude artifact "SoftServe Physical AI" (link on the [wiki page](../areas/softserve/physical-ai-site.md)).
- **Machine scope:** this Mac (`KN7X2Y65NX`) only.
- **Backed up:** ⚠ no remote. An archive of the folder (without its `.qa/` screenshots) sits in OneDrive `Projects/Physical AI site/_working files/repo-snapshot/`: `Physical-AI-Site-2026-12-09-v2.tar.gz` holds the second version (the file without `-v2` is the first); it goes stale with the next change to the site.
- **Contents:** `site/` (the published site: one data file per page under `site/data/`, four walkthroughs under `site/demo/`, videos under `site/media/`) · `tools/` (the checker, the layout measurer, the kit and publish tools; manual `tools/README.md`) · `docs/START-HERE.md` (what the site is, how to change, check and publish it, the state and the open decisions) · `CLAUDE.md` (the rules for a session opened there) · `links.json` (where each sales file opens; never published, never copied into a document: name the row key) → [physical-ai-site](../areas/softserve/physical-ai-site.md). Its working files and sales-file copies are in the SoftServe OneDrive, `Projects/Physical AI site/` (entry above).
- **Added:** 2026-12-09.
