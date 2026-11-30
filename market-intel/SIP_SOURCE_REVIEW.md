# SIP source review — 2026-11-30

Approved by Hypnotoad on 2026-11-30. Sources that SIP runs had been skipping or failing on were re-fetched (HTTP + box browser) and compared with what the other sources gave the same day. Full evidence: `SIP_SOURCE_RECHECK_2026-11-30.md`. Live skill text at the time of the change: `skills-snapshot/`.

## Verdicts

Re-fetch of the sources runs had been skipping, compared with what other sources gave the same day. Verdicts (versioned copy: `market-intel/SIP_SOURCE_REVIEW.md` in karizaco/minimax-cloud-outputs):

| Source | Verdict | Rule |
|---|---|---|
| CMoney rank pages (TW) | **Keep, HTTP required** | 100-row tables over plain HTTP; surfaced a missed Tier B (6190). Never `needs_browser`. |
| CMoney buzz (TW) | Optional | Post feed; browser only; sentiment/why-lines; never promotes; no ⚠️. |
| MOPS t05sr01_1 (TW) | **Keep, browser required** | Only same-day filings source; open → overnight_carry, midday → before tiering. |
| TPEx quotes / RelVol (TW) | Keep with label | Hard Cloudflare block (HTTP + browser). One try, Ray ID, label RelVol stale with the average's end date. |
| Stockhead (ASX) | Keep as cross-check | RSS first, browser on 403. Feeds the mandatory ASX PS ↔ tier cross-check (missed OBM, WCN on 2026-11-30). |
| lse.co.uk risers/fallers (EU) | Keep, browser seed | HTTP 403 always; top-10 added no new floor-cleared name on 2026-11-30. Midday re-pull optional. |
| EQS (EU) | Keep as cross-check | FN + ARIVA are the backbone (had every 2026-11-30 ad-hoc); EQS outages → ⚠️ only if FN/ARIVA also fail. |
| Yahoo JP rankings (Tokyo) | Accept skip | EEA geo-block; Kabutan primary covered everything. No ⚠️. |
| Market Index UV / gap (ASX) | Accept skip / browser context | Prior-close snapshots only; HTTP 403. No ⚠️. |



## Routine changes (Grok Bot, Fundamental)
- `taiwan-stocks-in-play` (open): CMoney ranks over HTTP; MOPS t05sr01_1 browser read of the prior evening into overnight_carry; TPEx stale-RelVol label.
- `taiwan-stocks-in-play-midday`: CMoney ranks over HTTP; MOPS t05sr01_1 since 09:00 before tiering (the parent must open it if the run has no browser); TPEx stale-RelVol label.
- `asx-stocks-in-play` / `asx-stocks-in-play-midday`: mandatory PS ↔ tier cross-check against MarkitDigital PS + Stockhead, logged in Source health.

## Evidence highlights (2026-11-30)
- CMoney ranks surfaced 6190 萬泰科 +8.8%, US$42.9m, RVol 3.45× (Tier B) that the Taiwan midday left out.
- MOPS t05sr01_1 had the 30 Nov evening filings (6274 land, 2344 fab phase 2, 8087 halt 12/1, 4174/7876 resume 12/1); t187ap04_L still held only 5 weekend rows at 20:12 Taipei.
- ASX missed OBM (+4.5%, A$21.0m, RVol 1.44×, 1Moz maiden resource) and WCN (+4.6%, A$623k, RVol 2.98×, Danvers maiden resource), both in the overnight PS feed and in Stockhead.
- TPEx: HTTP 403 and browser 403 (Cloudflare Ray a629bd6c8dda6b01).
