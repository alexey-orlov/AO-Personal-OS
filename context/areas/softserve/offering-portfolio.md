# Offering portfolio for hardware and simulation companies

_status: being drafted. Agreed at the 2026-11-24 1:1 as Alex's first piece of work after the move: a generalized, preliminary portfolio of what SoftServe R&D offers hardware and AI-device makers (simulation companies later), since the Jumpstarts alone are "not an offering for the industry". First piece (2026-12-08): the [Beyond R&D AI map](https://claude.ai/artifact/JMuYWpUx4QUp1WGoFdEvFB), which places 25 kinds of AI work for makers of physical products outside R&D and names three entry points; which one, if any, becomes an offer first is open._
_updated: 2026-12-08_

## Snapshot

- **Why it exists (1:1, 2026-11-24):** Alex drives hardware and AI devices end to end, offering and pipeline. First a generalized offering portfolio (solutions for hardware companies and for simulation companies, a few vertical offerings built from past projects), then existing accounts (pitched only Jumpstarts so far) and partners in parallel, the portfolio going to the NVIDIA and Google partner managers and Qualcomm. [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)
- **Alex's frame for hardware clients:** device makers with hardware, firmware and software, offered AI for their development process (the AI Jumpstart for Hardware & Embedded R&D, "R&D Jumpstart") and AI inside the product; enterprise AI (logistics, CRM, ERP) isn't R&D's. [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)
- **Past projects to package** (Speaker A's verdicts on Alex's list, likely Bohdan, inferred): Haemonetics, Shell, Zebra (on-device AI image masking on Qualcomm chips) and Logitech (new opportunities that week, Speaker A involved) in; DaVita and Trimble out; Sanofi likely out. Haemonetics would be packaged like an Oracle pack, a software artifact such as a tool that parses device logs, sold through a guided client process like the Jumpstarts' and possibly also to Abbott; NHS-style solutions don't fit (Agentic Enterprise, not Physical AI). [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)
- **The ground beyond R&D (map, 2026-12-08):** 25 kinds of AI work placed along the product's life: source and plan (parts supply risk, part cost and reuse, parts for production runs) · make (visual inspection, yield and scrap tuning, predictive maintenance, production scheduling, shop-floor assistant) · sell and document (quotes and configurations, spec compliance for bids, manuals and parts catalogs) · in the product (on-device AI, owner assistant, paid insights from device data) · service and returns (remote monitoring and predictive service, field technician assistant, spare parts planning and lookup, returns screening and refurbishment, technician scheduling and routing) · a quality and compliance rail under all of them (quality investigations, warranty and field quality, complaints and regulator reports, restricted substances, customs and tariffs, carbon footprint and product passport). Each card carries its market state (bought off the shelf · new vendor products · built in-house), vendors or builders, a proof point and our related work. **Verdict: most are bought as software products.** (chat, 2026-12-08)
- **Three entry points**, where AI must read data only the maker holds (device logs, telemetry, test records) and makers build in-house or only now get vendor products (chat, 2026-12-08):
  - **A · Service that reads the device:** remote diagnosis, technician briefing, returns screening, owner assistant. Builds on the Haemonetics device-log assistant (internal; the past project above) and the Briggs & Stratton and SCHUNK IoT platforms (public). Money: parts and service bring equipment makers 10–29% of revenue (Syncron, 2025) at about twice the equipment's margin (BCG, 2025). Buyer: VP Service, head of customer support.
  - **B · AI features owners use and pay for:** an owner assistant in the product's app, paid insights from device data, on-device AI (the R&D explainer's Edge AI candidate). Builds on Zebra's on-device AI and the SCHUNK machine-fault assistant (public) and ecobee's IoT platform (internal). Money: Oura's membership revenue $240.5M in nine months, +121% (IPO filing, 2026). Buyer: product line heads, head of the digital business.
  - **C · The R&D Jumpstart's agents, for the quality team:** agents that join test, production, warranty and complaint records, propose the root cause and draft the investigation for an engineer to sign; the Jumpstart's way of working sold to a new buyer. Money: warranty claims at 1.34% of sales for US computer makers (Warranty Week, 2024); quality costs at 6.8–9.4% of sales for medical-device makers (McKinsey). Buyer: VP Quality, regulatory affairs.
- **Boundaries of the map:** R&D work stays in the R&D Jumpstart (factory test failures among it; the explainer's chip design candidate too); robot intelligence and operation, the explainer's Field operations candidate included, go to the robotics practice; simulation and digital twins of plants and lines to the R&D practice's Simulations group; company-wide work with nothing product-specific (CRM, HR, finance, purchasing, negotiation bots) is out. (chat, 2026-12-08)
- **Where it lives:** builder and research in SoftServe OneDrive `Projects/Jumpstart for scientists/Market research/Beyond R&D map/` (`build.py` → `beyond-rnd-map.html`; research notes A–F under `research/`); edit the data in `build.py` and rerun it, never the HTML. The map is internal: Haemonetics and ecobee are not cleared for client material.

## Active threads

- **Beyond R&D AI map → the first offer.** Map published 2026-12-08 after a cold-read review; next, Alex picks which entry point, if any, to turn into an offer (Mine). (chat, 2026-12-08)
- **Vertical offerings from past projects, Haemonetics first:** how to focus it, which tools it uses (its partner footprint), a talk with the colleague who went deep on it, Abbott as a second account; then the teams on the other kept projects (Shell, Zebra, Logitech). Not started in the wiki's record. [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)

## People

- Bohdan — engagement lead; likely Speaker A of the 2026-11-24 1:1 that set the direction (inferred).
- Dmytro (likely Dudchenko, inferred) — his slides and how he approaches new prospects, for a brain-dump.

## Decisions

- 2026-11-24 — hardware and AI devices first; a generalized offering portfolio before existing-account and partner work — [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)

## Open loops

Mine:
- **Pick which of the map's three entry points, if any, becomes an offer first.** (chat, 2026-12-08)
- **Draft the portfolio itself** (solutions for hardware companies and for simulation companies; a few vertical offerings from past projects), then take it to the NVIDIA, Google and Qualcomm partner managers; a brain-dump with Dmytro on his slides and how he approaches new prospects. [1:1](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md)

## Activity

- 2026-12-08 — [Beyond R&D AI map](https://claude.ai/artifact/JMuYWpUx4QUp1WGoFdEvFB) (chat, 2026-12-08) — page created; 25 kinds of AI work for makers outside R&D along the product's life, mostly bought as software; three entry points where AI reads the maker's own device data.
- 2026-11-24 — [1:1 on Alex's focus after the move](calls/2026-11-25_092814_one-on-one_20261124144031AE96DFF0.md) — the portfolio agreed as the first piece of work; past projects to package.
