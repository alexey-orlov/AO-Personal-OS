# podcast-streaming — daily YouTube podcast digest (n8n)

Cloud automation (runs in n8n cloud, not on this machine): watches 8 YouTube channels (a16z, Y Combinator, SaaStr AI, Lenny's Podcast, Peter H. Diamandis, How I AI, Aakash Gupta, Every), transcribes new videos (RapidAPI youtube-transcript3, English track), summarizes them (OpenAI gpt-5-mini), and delivers a daily digest to Telegram + Gmail at 05:00 Pacific (America/Los_Angeles, since 2026-12-02; it ran at 07:00 Kyiv before Alex's move to San Francisco).

**Telegram routing (since 2026-06-11):** all three sends — the digest, the ⚠️ feed-health alert, and the 🎙️ crash alert from the error-alerts workflow — go to the **"AO Personal OS" forum group → 📰 Daily Digest topic** (`message_thread_id` from `automations/telegram/topics.env`, slug `daily-digest`), not the legacy 1:1 DM. The group chat id is set directly in the n8n nodes but **redacted to `REDACTED_GROUP_CHAT_ID` in the exported JSON here** (same convention as `telegram-inbox/export.sh`); on re-import, restore it from Keychain (`TELEGRAM_GROUP_CHAT_ID`).

This folder holds the exported workflow JSON (disaster-recovery copy + reviewable diff history) and this doc. The live system is in n8n: <https://alexorlovco.app.n8n.cloud>

## Workflows in n8n

| Workflow | ID | State |
|---|---|---|
| Podcast streaming v3 (resilient) | `Qh5MoiJAkZRxtzhE` | **active** (the live one) |
| Podcast catch-up (backfill) | `cFiWOSiHW2YzxV6L` | active while the Dec 2026 catch-up runs; deactivate when its queue is empty (see Ops) |
| Podcast streaming — error alerts | `k2xuGa0yG0pQFVff` | active (Telegram alert on crash) |
| Podcast streaming v2 (HTTP fetch) | `n080pOslXURMbcRY` | deactivated 2026-06-11, kept as rollback |
| Podcast streaming (v1) | `OK7wK3MTUlSfoLeN` | inactive, historical |

## Why v3 exists (incident 2026-06-09..11)

YouTube throttles n8n cloud's shared egress IP for `youtube.com/feeds/videos.xml`. On Jun 9 and Jun 10 six of seven feeds silently failed (only "How I AI" got through); on Jun 11 all seven failed and the run errored. v2 only alerted when **all** feeds failed, used a fixed 24h window, and had a dedup map that was read but never written — so any video missed once was lost forever. Videos without a ready transcript were silently dropped too ("Transcript empty?" false branch led nowhere).

## v3 design — reliability via redundancy + a persistent ledger

- **Dual-path fetch.** Every feed is fetched twice in parallel: direct XML and via `api.rss2json.com` (their servers fetch YouTube from a different IP pool). Results are merged and deduped per videoId; a feed counts as healthy if either path succeeded.
- **Persistent ledger** in `workflowStaticData`: every discovered video gets `status: discovered`; only after its Telegram message actually delivers does it become `sent`. Entries pruned after 14 days.
- **Discovery 3×/day** (05:00 digest run + 11:00 + 17:00 discovery-only runs, America/Los_Angeles), 72h lookback. As long as *any* of those ~6 daily fetch attempts (3 runs × 2 paths) succeeds within 72h of publish, the video lands in the ledger and is delivered at the next digest. A video is lost only if every attempt fails for 3 days straight.
- **Digest at 05:00 Pacific** sends everything still unsent (oldest first, max 15/run). A failed morning self-heals with zero loss: the videos stay `discovered` in the ledger and ride along in the next successful digest. (No active retry — the ledger + 72h lookback *is* the retry.)
- **No-transcript videos** are retried at each digest for 36h, then delivered link-only. Nothing is silently dropped.
- **Quiet by default — only pings when there's something to act on.** Sends the digest when there are new episodes; sends a standalone ⚠️ feed-health alert when a channel has had no successful fetch (either path) for 36h+; otherwise **silent**. There is deliberately no "all good / nothing new" heartbeat (removed 2026-06-11 at Alex's request). Liveness signal = the near-daily real digest + the crash alert below.
- **Failure handling**: feed/transcript/model/send nodes all `continueRegularOutput` + retries, so one bad item can't kill the run. A genuine crash (e.g. a Code node throwing) fires the error-alerts workflow → Telegram alert.
- **Summarizer circuit breaker** (`Model health` → `Model OK?`): before any transcript is fetched, one tiny OpenAI call. If it fails (no credits, bad key, retired model), the run fetches nothing (no RapidAPI credit spent), every video stays queued, and `Send model alert` posts the cause and the fix to the Daily Digest topic. Keep its model in sync with `Message a model`.
- **Per-video summary failure** (`Resolve insights`): a video whose summary came back empty or broken stays queued and retries at the next digest (`modelFails` counter in the ledger); after 3 failures it goes out link-only. The digest footer says how many failed and why. Before 2026-12-02 such videos went out as "No insights extracted" and were marked sent.
- **Transcript API refusals** (HTTP 429, e.g. the free plan's monthly quota): the video stays queued and the footer names the cause and the fix (Pro plan).
- **English track**: `Fetch transcript` passes `&lang=en`; without it the API returned an Arabic auto-translation for some videos.

## Why the circuit breaker exists (incident 2026-10-07 → 12-02)

The OpenAI account ran out of prepaid credits around 2026-10-07 (`insufficient_quota` / `credit_balance_exhausted`; n8n shows it only as "The service is receiving too many requests from you"). For eight weeks every summary failed, yet each run "succeeded": the digest went out with a transcript excerpt and "No insights extracted", marked the videos sent, and wrote nothing to the knowledge base. Nothing alerted. On top of that, from 10-22 to 11-23 no transcripts came back at all, most likely because the RapidAPI free plan (100 requests a month, hard limit) ran out (inferred; the n8n execution history no longer reaches back that far). Fix on 2026-12-02: the circuit breaker, per-video retry, 429 handling, `&lang=en`, canonical youtube.com links from the rss2json path, and the catch-up workflow below for the 146 episodes that went out without summaries.

## Security note — no public trigger (incident 2026-06-11)

v3 originally had a public `webhook` trigger (`/webhook/podcast-stream-v3-run`) for manual/backfill runs. The URL got committed to this repo, git-autosync pushed it to GitHub, and within the hour a GitHub-commit-scraping bot probed it — firing a digest-mode run that sent a spurious "no new episodes" message at a random hour. The webhook has been **removed**: that path now 404s, neutralizing the already-leaked URL. Lesson (now a hard rule in the root `CLAUDE.md`): never commit a live trigger URL for a side-effectful/paid automation.

## Ops

- **Manual run**: open v3 in the n8n canvas and click **Execute workflow** (the manual trigger runs in digest mode). Caveat: manual canvas executions don't persist `workflowStaticData`, so sent-marks from a canvas run are discarded and the next scheduled run may re-send those items. Fine for a one-off test; for anything that must persist the ledger, let a scheduled run do it.
- **One-off backfill / seeding** (rare — e.g. the 2026-06-11 recovery): temporarily add a `webhook` trigger with a fresh random path + Header-Auth credential → `Mode: digest`, run it with `?markSent=<id1>,<id2>` / `?lookbackHours=96` (the `Parse + discover` node still reads those query params), then delete the webhook again. Do **not** leave a public webhook active or commit its URL.
- **Add/remove a channel**: edit the `FEEDS` array in the `Split feeds` code node (channel name + channel ID), then re-export the JSON here.
- **Change schedule / timezone**: the two Schedule Trigger nodes (`Schedule 05:00 PT (digest)`, `triggerAtHour` 5; `Schedule 11:00/17:00 PT (discovery)`, 11 + 17) and the catch-up's `Schedule 05:15 PT (catch-up)`; both workflows' timezone is `America/Los_Angeles` in settings, so the hours follow PST/PDT. The knowledge-base fold routine ("Daily knowledge refresh based on podcast-insights summary", cron `3 5 * * *` UTC) folds each digest about 16 h after it goes out. Before the move it ran only 3 minutes after the winter-time digest (05:00 UTC), so it often ran before the capture file landed; on 2026-12-02 it found nothing at 05:03 while the digest's file arrived at 05:06.
- **Rollback**: deactivate v3, reactivate v2 (`n080pOslXURMbcRY`) — and note you're back to the silent-loss behavior. n8n's own version history (workflow → History) holds every saved version of v3, including the one before the 2026-12-02 fix.
- **Catch-up after an outage** (`Podcast catch-up (backfill)`, `cFiWOSiHW2YzxV6L`): re-runs a fixed list of episodes through the same transcript + summary nodes. Its `Next batch` node holds the list and two queues: `catchup` goes to the Daily Digest topic as "🗂 Podcast catch-up" cards (4 a day at 05:15 Pacific, newest first) and to the knowledge base; `silent` goes to the knowledge base only, 8 per run, via the `Every 10 min (silent batches)` trigger, which stays **disabled** except while that queue runs (every tick is an n8n execution). Before each batch it checks OpenAI (`Model health`, silent on failure since v3 already alerts) and the RapidAPI plan (`Transcript plan`: one request; under 1,000 requests a month it stops and reminds once per 72 h, so the free quota stays with the daily digest). Capture files land in `context/knowledge/podcasts/_inbox/<stamp>-catchup.json` / `-silent.json`. A failed capture alerts; a silent batch then stays queued. The Dec 2026 list: 82 episodes from 2026-11-03..12-01 as catch-up (first batch 2026-12-02, then 4 a day), 64 from 10-07..11-02 silent (ran 2026-12-02 05:30–06:51 UTC in 9 batches, all 64 with summaries; one needed the retry). The list came from the "Youtube podcasts digest" emails; 7 short Every clips from 11-17 that the emails linked only through rss2json redirects are not in it. When both queues are empty, deactivate the workflow. To reuse it for a future gap: replace `LIST` in `Next batch`, clear the workflow's static data (or recreate the workflow), activate.

## Knowledge-base capture (side-channel → repo)

A side-channel branch off `Build Digest` persists the morning's insight cards to the repo so the `podcast-insights` knowledge base can fold them (see `automations/podcast-knowledge/`). Strictly additive and isolated from delivery:

- `Build Digest` → **`Build KB JSON`** (Code) → **`PUT to GitHub`** (HTTP Request). The digest's own branches (`Email digest?`, `Build Telegram Digest`) are untouched.
- `Build KB JSON` reads `$('Resolve insights').all()` (the pristine per-video output — has `videoId` + `anchorQuote`, which `Build Digest` drops) and emits `{schema,runStamp,episodes:[…]}`; returns nothing on zero-episode mornings.
- `PUT to GitHub` `PUT`s it to `contents/context/knowledge/podcasts/_inbox/<runStamp>.json` on `main`. Path is keyed on the run stamp, so a re-run 422s harmlessly (no clobber).
- **Both nodes are `onError: continueRegularOutput`** — a GitHub/auth failure is swallowed, so the digest always sends; the curator's Gmail fallback (Path B) covers any skipped capture.
- Auth: n8n credential **`GitHub PAT (AO-Personal-OS) v2`** (`httpHeaderAuth`, id `BNjgcEg64fLzU1gU`), header `Authorization: Bearer <fine-grained PAT>`. Checked working on 2026-12-02 (GitHub sent no expiry header). If it is ever revoked, `PUT to GitHub` in v3 fails without an alert (the digest is unaffected and the curator's Gmail fallback covers it); in the catch-up workflow a failed capture alerts. Token setup: `automations/podcast-knowledge/README.md` § Setup.

## Dependencies (single points of failure, by design tolerated)

- RapidAPI `youtube-transcript3` (transcripts), n8n credential `rapidapi_header`. Plans: Basic $0 = 100 requests/month, **hard limit**; Pro $5/mo = 10,000 (1 request/s; the node waits 1.5 s between calls). The daily digest alone uses ~60–90 a month plus retries, so Basic runs out in busy months; Pro is the intended plan. The monthly quota resets on the subscription day (around the 23rd). A missing transcript waits 36 h, then goes out link-only; a 429 keeps the video queued and is named in the footer.
- OpenAI `gpt-5-mini` (summaries), n8n credential `OpenAi account`. **Prepaid credits**: at $0 every call returns 429 `insufficient_quota`. Cost is roughly $0.01–0.02 per episode (estimate). Auto-recharge in OpenAI billing prevents a repeat. Failure is caught by the circuit breaker (alert + queue), never sent as an empty digest.
- Telegram bot (AO) — delivery failure leaves videos unsent; they resend next digest.
- Gmail OAuth — email failure is non-fatal (Telegram is primary).
- `api.rss2json.com` — fallback path only; if it dies, direct fetch still works (and vice versa).

## Files

- `workflow-v3.json` — export of the live workflow (name, nodes, connections, settings). Re-export after any change in the n8n UI:
  `security find-generic-password -s N8N_API_KEY -w` → `GET /api/v1/workflows/Qh5MoiJAkZRxtzhE` → keep `name,nodes,connections,settings`.
- `workflow-error-alerts.json` — export of the error-alerts workflow (`k2xuGa0yG0pQFVff`), same shape.
- `workflow-catchup.json` — export of the catch-up workflow (`cFiWOSiHW2YzxV6L`), same shape, with the Dec 2026 episode list.
- **Redaction rule for both exports:** replace the group chat id with `REDACTED_GROUP_CHAT_ID` before committing (the id lives in Keychain as `TELEGRAM_GROUP_CHAT_ID` and in the live n8n nodes; never commit it — see `telegram-inbox/export.sh` for the same convention).
