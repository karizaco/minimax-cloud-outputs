---
name: ASX stocks in play
description: >-
  Use this when scanning or digesting ASX (Australian) stocks in play — gaps,
  unusual volume, breakouts, price-sensitive announcements, TECH_WATCH
  technicals, or weekday open/midday mover digests.
---
# ASX stocks in play

Use this when finding or digesting Australian Securities Exchange names that are actionable right now (gaps, unusual volume, breakouts, material news,halts) — including weekday open/midday scans.

Finviz does **not** cover ASX primary listings. Do not use it as the ASX screen.

## Shared pipeline

Always run [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline) **after** gathering sources and **before** writing the dated digest. That pipeline covers **Soft-A** tiering, **holiday skip** (before any movers scrape), Source health **table**, overnight carry, fetch→browser fallback, and **stricter chat** (A / Soft-A / material TECH_WATCH / material C).

- **Holiday skip first:** if ASX cash is fully closed for the slot date, write a short holiday-skipped file, do not chat (unless a manual test), and stop — no scan.
- **Normalize → merge → rank** into one digest (never publish separate per-site lists). Tiers: **A → Soft-A → TECH_WATCH → B → C**.
- **Fetch-fail → headed browser** for that blocked URL only; mark failed sources and continue.
- **After-close → next-open:** write `overnight_carry` when material catalysts print after the cash close; on the next `open` slot, load the prior digest’s `overnight_carry` into an Overnight → open annex.
- Include a **Source health table** (not a single line) in every digest file — one row per attempted source (`ok` | `blocked` | `browser` | `skipped`).


## Mandatory browser steps (locked 2026-10-14; pointer updated 2026-10-18)
Follow the pipeline's **Mandatory browser steps**, **Browser-only sources (locked 2026-10-18)** and Cloudflare rule in [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline). They cover no plain fetch first, desktop-agent ownership, the Computer fallback plus one retry, and the `⚠️ Skipped:` line in chat **and** in the file.
ASX browser-only pages: Market Index `/scans/highest-turnover` and `/scans/unusual-volume` (required), plus `/scans/gap-up` and `/scans/gap-down` (optional). **The run itself reads them in the desktop browser and merges the rows before tiering**, as in the 2026-10-15/10-16 opens. A headless helper hands them back to the desktop agent and never skips them.
**Unusual Volume / gap-up / gap-down are end-of-day snapshots (verified in the browser 2026-10-20, 13:10 AEDT, in session):** their header reads "At the close: <previous trading day>" all session. There is no intraday mode, date selector or tab, and a hard reload changes nothing; highest-turnover is the live one ("Delayed hh:mm"). Keep reading all three every open and midday as **prior-session context** (yesterday's unusual-volume names = carry-over candidates). Take intraday volume discovery from highest-turnover, top-gainers/losers and the TradingView unusual-volume mover list / RVol. In Source health write `EOD snapshot (prior close)`, which is expected and **not** a ⚠️ line. Flag ⚠️ only if a page fails to load, or its "At the close" date is older than the previous trading day.

## Market Index scans — PRIMARY mover source, REQUIRED every run (locked 2026-10-14)
Market Index is the primary source for ASX movers, ahead of TradingView (user, 2026-10-14). It must never be skipped; TradingView and Yahoo only fill in or cross-check.
Start from `https://www.marketindex.com.au/scans` (the index of scans) and use these exact links. Verified 2026-10-14 with plain HTTP: `/scans/top-gainers`, `/scans/top-losers` and `/scans/trading-halts` have their tables in the HTML, so parse them every run. `/scans/highest-turnover`, `/scans/unusual-volume`, `/scans/gap-up` and `/scans/gap-down` load their tables by JavaScript (quoteapi), so HTTP returns no rows. They are browser-only: open them in the desktop browser **within the run** (see Mandatory browser steps above; the old after-run "parent browser pass" is retired 2026-10-18). Read the rows (ticker, % change, value or volume ratio) and merge them before tiering. If the run had to hand them back, the desktop agent reads them, then appends a short addendum to the open file (plus a follow-up chat note only if a new name qualifies). Never guess URLs (there is no `/most-active` and no "movers" page). If a required table fails (non-200 or zero rows), flag it in the chat brief and never skip it silently.

## TradingView MCP rate-limit

When using **`user-TradingView Local`**, follow [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline) §2b request budget (~**20 calls/min**, ~**200/hour**):

1. Prefer **one** `run_screener` for this market’s core movers universe — or HTML movers seed with **no** screener if local lists already cover discovery.
2. On **HTTP 429** or empty screener: **STOP** further `run_screener` retries. Do **not** also hit `scanner.tradingview.com` directly.
3. Quotes: **one** `get_symbol_data_batch` (≤50, `EXCHANGE:TICKER`) on the merged candidate set → serial `get_symbol_data` only for batch `missing` / hard fail (cap ≤10); prefer Yahoo/local confirm.
4. `get_news` only for top floor-cleared candidates (cap ~5–8); local catalysts first when available.
5. Soft target **≤12–15** TV MCP calls per digest slot. Log 429 once in Source health; continue with HTML movers + market-specific sources.


## Definition

A stock is **in play** when there is a fresh, tradeable reason to look **now**: a price/volume dislocation and/or a material catalyst — not mere forum hype.

### Liquidity floor (required)

- Last price ≥ **A$0.05**
- Market cap ≥ **A$30m** *or* session turnover ≥ **A$150k** by mid-morning (~10:40 Sydney); raise turnover toward **A$400k** by midday (~13:00) when volume has had time to print
- Prefer relative volume (vs ~10-day average) ≥ **1.5×**; require ≥ **2×** for purely technical (no catalyst) names
- Prefer primary ASX ordinary shares; de-dupe Cboe dual prints when both appear

### Triggers (need ≥1 after the floor)

| Trigger | Guidance |
|--------|----------|
| Gap | |open − prior close| / prior ≥ **4%** (soft alert from ~3%; hard from ~5%) |
| Day move | |chg%| ≥ **5%** if mcap ≥ A$500m; ≥ **8%** for smaller names (soft from ~4–5% with strong RVol OK) |
| Unusual volume | Rel vol ≥ **3×** and |chg%| ≥ **2%** |
| Breakout / breakdown | Day high/low vs prior range with volume confirmation |
| Catalyst | Price-sensitive ASX announcement (see include/exclude) |
| Halt / reinstatement | Always candidate if liquid enough |

### Catalyst include

Trading halt / pause / suspension / reinstatement; progress reports (drilling, contracts, offtake, FDA/regulatory); takeover / scheme / NBIO updates; placements / entitlement offers; material contracts; guidance / earnings surprises; major board/CEO changes when flagged price-sensitive.

### Catalyst exclude / down-rank

Appendix 2A/3B/3G/3H alone; cleansing notices alone; routine director interest / substantial holder (unless large/activist); NTA/LIC monthlies; AGM date notices; ETF/bond admin; HotCopper hype with no PS flag and thin turnover.

### Ranking and sort order

1. Tier by quality: **A** → **Soft-A** → **TECH_WATCH** → **B** → **C**:
   - **A** — liquidity floors + **elevated RVol** (prefer ≥1.5×; hard ≥2× when that is the market’s technical bar) + **price-sensitive same-session catalyst**
   - **Soft-A** — liquidity floors + **high-material same-session catalyst** + **soft / missing RVol**. Tag `SOFT_A`. Sort Soft-A **after** hard A, **before** TECH_WATCH, by session dollar volume within Soft-A.
     - Soft-A catalysts include **operating/progress PS** (drilling, testwork, production, contracts, guidance) **equally with** M&A / schemes — never fill the Soft-A primary cap with quiet **placements / entitlement offers / secondary raisings** while dropping progress-report Soft-A that has stronger tape.
     - **Placements / secondaries** are often **neutral-to-dilutive** — Soft-A them only when the tape is clearly reacting (elevated $vol or gap); do not treat “placement announced” as automatically bullish Soft-A.
   - **TECH_WATCH** — liquid technical Soft-B (see section below); tag `TECH_WATCH`
   - **B** — liquidity + RVol / move (≥~2× for pure technical), no (or weak) PS
   - **C** — halt/reopen watch
2. **Within each tier, sort by session traded dollar volume (price × volume) descending** — most liquid “in play” activity first.
3. Discard sub-floor names. Cap digests at about **5–8** names (plus a short halt watch if useful).

### TECH_WATCH tier (technical Soft-B)

Between Soft-A and B. For liquid technical setups that fail pure-technical RVol ≥ **2×** but clearly trade on size (continuation / episodic pivot, bottom bounce, HTF breakout, unusual strength without fresh PS).

**Eligibility (all required):**
- Liquidity floors for the slot (open ~A$150k / midday ~A$400k turnover as applicable; price ≥ A$0.05; mcap or turnover rule)
- Day-move or gap meets soft guidance (≥~4–5% with tape, or hard day-move thresholds)
- Session **dollar volume** ≥ the slot’s turnover floor (prefer well above floor)
- RVol soft / missing or roughly **1.0–2.0×** (if RVol ≥ **2×** and no PS → prefer Tier **B**)
- No same-session PS required
- Tag `TECH_WATCH`

**Sort:** after Soft-A, before B, by session $ volume desc.

**Chat:** include **material TECH_WATCH** on `midday` / `manual` when $vol clearly clears the midday floor; on `open`, only if $vol already looks midday-scale. Quiet otherwise unless A / Soft-A / material C also clear.

## Persistence

After every successful run (routine or manual), **save the digest** to:

`/home/box/asx-in-play/YYYY-MM-DD-<slot>.md`

- `<slot>` = `open` (~10:40 Sydney), `midday` (~13:00), or `manual` / `test-eod` for ad-hoc runs
- Include: run time, market open/closed, sort note, tier tables (ticker, price, chg%, RVol, mcap, $ volume, trigger, why), halt watch, **Source health table**, sources
- When after-close / post-session price-sensitive catalysts exist (e.g. late ASX anns after cash close), require an **`overnight_carry`** section: ticker, headline, why it matters for the **next open**
- On the **`open`** slot: load the prior digest’s `overnight_carry` (if present) into an **Overnight → open annex**; re-check gap/halt/liquidity at the open; promote to A / Soft-A / TECH_WATCH / B only if floors + tape still clear
- **Chat only if** any Tier **A** or **Soft-A**, **material TECH_WATCH** (see TECH_WATCH chat rule), or **material Tier C** (fresh halt/reopen risk, overnight_carry that still matters). Manual / user-requested test runs may always chat a short summary. Quiet chat on empty tape / holiday skip — still write the dated file.

## Source stack (priority order)

For each source: try HTTP fetch / API first; **if fetch blocked (403 / Cloudflare / WAF / empty shell / tiny JS-only shell) → open that URL only in the headed desktop browser**, scrape what you need, continue. **Empty/tiny JS shells count as fail** — browser required before `blocked`. Known-fragile: **HTTP first**; headed browser only when blocked/empty. **Require headed browser** for Market Index gap / unusual-volume / most-active when HTTP returns an empty JS shell, and for HotCopper on Cloudflare 403 — do not skip those scans silently. Do not block the whole digest on one dead source — mark it in the Source health table and move on.

### Pass 1 — Candidate universe (price / volume)

1. **TradingView Australia movers** (primary discovery — MCP `run_screener` preferred; on 429 use HTML seed + batch/per-symbol fallback per TradingView MCP rate-limit):
   - Gainers: `https://www.tradingview.com/markets/stocks-australia/market-movers-gainers/`
   - Losers: `https://www.tradingview.com/markets/stocks-australia/market-movers-losers/`
   - Unusual volume: `https://www.tradingview.com/markets/stocks-australia/market-movers-unusual-volume/`
   - Most active: `https://www.tradingview.com/markets/stocks-australia/market-movers-active/`
2. Optional merge: **Yahoo Finance AU** predefined screeners / charts for backup lists and math (`day_gainers_au`, `day_losers_au`, `most_actives_au`; chart endpoint for `{CODE}.AX`).
3. Optional browser: **Stockbeep Australia** (`https://stockbeep.com/au` and alert filters) for gaps, day/range breaks, RVol spikes.

### Pass 2 — Confirm math

For shortlisted tickers, confirm last, gap%, session volume, RVol, turnover, mcap via Yahoo chart and/or ASX company header:

`https://asx.api.markitdigital.com/asx-research/1.0/companies/{CODE}/header`

### Pass 3 — Catalyst (ground truth)

**ASX MarkitDigital public announcements** (no API key; preferred):

`https://asx.api.markitdigital.com/asx-research/1.0/markets/announcements?page=0&itemsPerPage=100&priceSensitiveOnly=true`

- Use **`priceSensitiveOnly=true`** (not a bare `priceSensitive` flag).
- Paginate as needed. Match tickers; keep include-types; drop admin noise.
- PDFs: `https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/{documentKey}`
- UI fallback: `https://www.asx.com.au/markets/trade-our-cash-market/todays-announcements`

Secondary (often Cloudflare — **if fetch blocked → browser that URL only**):

- HotCopper PS: `https://hotcopper.com.au/announcements/asx?price_sensitive=1` (attention/catalyst mirror; never sole signal)
- Market Index scans/anns: `https://www.marketindex.com.au/scans` (gap-up/down, unusual-volume, trading-halts, top gainers/losers) and `https://www.marketindex.com.au/asx/announcements`

### Pass 4 — Narrative (optional)

- Stockhead RSS: `https://stockhead.com.au/feed/` — Morning Feed / Lunch Wrap / Closing Bell for “why” — on HTTP 403, open https://stockhead.com.au/ in the browser inside the run (pipeline Browser-only sources, 2026-10-19); never skip without that retry. Headlines carry company names, not codes — map names to tickers via the PS list / Closing Bell tables.

### Pass 4b — PS ↔ tier cross-check (mandatory, locked 2026-11-30)

Before writing the file (both slots), reconcile **every** price-sensitive announcement in the window (overnight + same-session MarkitDigital `priceSensitiveOnly=true`) plus every ticker named in today's Stockhead stories against the tier table:
1. Quote each one (Yahoo `.AX`: chg%, A$ turnover, RVol vs 5–10d avg).
2. Any name that clears the slot floors (open A$150k / midday A$400k turnover, A$0.05 price) **and** is up/down ≥ about 4% or has RVol ≥ 1.5× must appear in a tier (A / Soft-A / TECH_WATCH / B) **or** carry an explicit one-line exclusion reason in the file (e.g. `below floor`, `admin/non-material`, `already priced`).
3. Record the count in Source health: `PS cross-check: N PS names, M tiered, K excluded with reason, 0 unexplained`.
Why: on 2026-11-30 the overnight PS feed and Stockhead both carried OBM (Ora Banda, maiden 1Moz Little Gem resource; +4.5%, A$21.0m, RVol 1.44× — Soft-A quality) and WCN (White Cliff, maiden 20.4Mt Danvers copper resource; +4.6%, A$623k, RVol 2.98×), and neither was tiered.
- Small Caps / AFR only as colour if needed; don’t block the digest on paywalls

## Open vs midday emphasis

`midday` runs use the pipeline's **MIDDAY mode** (delta on the open file, ≤ about half its length; locked 2026-10-18).

- **~10:40 Sydney:** overnight/pre-open PS announcements, gaps, early RVol, Soft-A progress reports (not just placements), halts/reopens; lower turnover floor (~A$150k); pull prior `overnight_carry` into annex; TECH_WATCH only if $vol already midday-scale (free data often ~15–20 min delayed).
- **~13:00 Sydney:** **mandatory** Soft-A progress-report refresh + **TECH_WATCH** promotion for liquid technicals; sustained RVol / day moves; higher turnover floor (~A$400k); Stockhead Lunch Wrap if available; **Pass 4b PS ↔ tier cross-check is mandatory**; write `overnight_carry` when relevant near EOD.

## Output

1. Write `/home/box/asx-in-play/YYYY-MM-DD-<slot>.md` as above (including **Source health table**; `overnight_carry` when after-close catalysts exist; Overnight → open annex on `open`; holiday-skipped stub when applicable).
2. **Chat only if** Tier **A** / **Soft-A** / **material TECH_WATCH** / **material Tier C** — short digest: ticker, trigger, one-line why; order = tier (A → Soft-A → TECH_WATCH → B → C) then dollar volume desc. **TECH_WATCH: one ticker per line** (never several on one line joined by `|` / `·`). Manual tests may always summarize.
3. Stay quiet in chat if nothing actionable (and on holiday skip) — still save the dated file.

## Anti-patterns

- Finviz for ASX primaries
- HotCopper forums as primary signal
- CommSec “most traded” (often weekly client activity, not live market)
- Treating every % gainer under A$0.05 / tiny mcap as in play
- Sorting only by % change or subjective “story quality” inside a tier
- Burying high-catalyst soft-RVol names only in Tier B when Soft-A fits
- Chat-only delivery with a Source health **line** instead of a **table**, or chatting empty-tape / holiday noise
- Ranking separate per-site lists without normalize→merge
- Silent empty catalysts when HotCopper/Market Index need a browser
- Forgetting overnight carry on the morning open after a late PS print
- Scanning through a full ASX holiday without the pipeline skip
- Filling Soft-A primary with quiet placements/schemes while dropping progress-report Soft-A with stronger tape
- Treating placements/secondaries as automatically bullish Soft-A
- Dropping liquid technicals (soft RVol, large $vol) with no TECH_WATCH home
- Skipping Market Index gap/unusual-vol or HotCopper when they need a browser
- Retrying TradingView `run_screener` (or direct scanner.tradingview.com) after HTTP 429
- Serial `get_symbol_data` for dozens of names when one `get_symbol_data_batch` (≤50) would cover them
- `get_news` on every mover instead of top floor-cleared candidates only
- Marking `blocked` on empty/tiny JS shell without a headed browser attempt
