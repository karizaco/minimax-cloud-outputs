---
name: Stocks in play pipeline
description: >-
  Use this when running any ASX/Tokyo/Europe/US/Taiwan stocks-in-play digest —
  normalize→merge, Soft-A tier, TECH_WATCH, holiday skip, fetch→browser
  fallback, overnight carry, source-health table, and chat-only-if-actionable
  rules.
---
# Stocks in play — shared pipeline

Use this whenever running any regional stocks-in-play digest (ASX, Tokyo, Europe, US, **Taiwan**). **TECH_WATCH** applies to ASX / US / Tokyo / Taiwan / **Europe** skills. Apply **after** the market-specific skill’s universe/floors, and **before** writing the dated digest.

## 0) Exchange holiday skip (required first)

Before scanning, check whether the **target venue(s) for this slot** are closed for a full holiday.

| Market | Skip when | Early-close days |
|--------|-----------|------------------|
| **ASX** | ASX cash market closed | Still run (note early close) |
| **Tokyo** | JPX cash equities closed | Still run |
| **US** | NYSE/NASDAQ closed | Still run (note early close) |
| **Europe `open`** | **LSE** closed | Still run |
| **Europe `midday`** | **Xetra** closed (primary continent tape) | Still run |
| **Taiwan** | **TWSE / TPEx** cash equities closed | Still run (note if any early close) |

On a full holiday skip:
1. Write a short file `/home/box/{market}-in-play/YYYY-MM-DD-<slot>.md` noting **holiday — skipped**.
2. **Do not chat** (unless the user manually asked for a test).
3. Stop — no movers scrape.

### 2026 full-closure dates (verify yearly; subject to exchange updates)

**ASX:** 2026-01-01, 01-26, 04-03, 04-06, 04-25 (Sat), 06-08, 12-25, 12-28. Early: 12-24, 12-31.

**JPX:** 2026-01-01..01-03, 01-12, 02-11, 02-23, 03-20, 04-29, 05-03..05-06, 07-20, 08-11, 09-21..09-23, 10-12, 11-03, 11-23, 12-31.

**LSE (Europe open):** 2026-01-01, 04-03, 04-06, 05-04, 05-25, 08-31, 12-25, 12-28. Early: 12-24, 12-31 (~12:30 London).

**Xetra / DE (Europe midday):** treat German public holidays that close Xetra as skip for `midday` (incl. Good Friday / Easter Monday / Christmas / New Year aligned with DE; also Labour Day 05-01 when Xetra closed). When unsure, check Deutsche Börse / Xetra calendar for that date.

**NYSE/NASDAQ:** 2026-01-01, 01-19, 02-16, 04-03, 05-25, 06-19, 07-03, 09-07, 11-26, 12-25. Early: 11-27, 12-24 (~13:00 ET).

**TWSE / TPEx (Taiwan):** 2026-01-01; 02-12..02-20 (Lunar New Year cluster incl. settlement-only / makeup); 02-27; 04-03..04-06 (Children’s Day / Tomb-Sweeping); 05-01; 06-19; 09-25; 09-28; 10-09..10-10; 10-25..10-26; 12-25. Source: TWSE holidaySchedule. Re-check yearly.

Also skip weekends for all. Re-check official calendars each January.

## Mandatory browser steps (locked 2026-10-14, Hypnotoad)
Browser steps are REQUIRED, not optional fallbacks. When a required source returns a 403, an empty or JS-only page, or a bot check over plain HTTP, open that exact URL in the desktop browser during the run (the Europe run on 2026-10-14 did this for LSE pages, so it works). If the browser step can't be done or fails, the chat brief must end with a line starting `⚠️ Skipped:` that names each source and the reason, **and the same `⚠️ Skipped:` line must be written into the digest file** (a `## ⚠️ Skipped` section just above Source health; updated 2026-10-18). A skip recorded only in the Source health table, or only in chat, is a rule violation. Before a run calls a source "unavailable" or "needs browser", test the exact URL; never guess URLs or assume a capability is missing.

**Cloudflare rule (locked 2026-10-16, all markets):** a Cloudflare / "verify you are human" interstitial on HTTP is NOT a skip reason — open the page in the desktop browser and complete the checkbox challenge; list it under `⚠️ Skipped:` only if the browser genuinely could not get through (say why). If the browser itself fails to attach, retry once before skipping.

## Browser-only sources (locked 2026-10-18, Hypnotoad)
These pages never return usable data over plain HTTP from the box (see `shared-research/source-health-2026-10-16.md` and the 10-05→10-16 Source health tables). **Open them straight in the desktop browser. No plain fetch first.** finanzen.net ad-hoc was removed from this list on 2026-11-10 (replaced by HTTP-first FinanzNachrichten / ARIVA in the Europe skill); do not open or skip finanzen.net as a mandatory daily source.

| Market | Page | Exact URL | Browser notes |
|---|---|---|---|
| Europe | Stooq PL session stats | https://stooq.pl/t/s/?m=pl | JS proof-of-work; HTTP is a 796-byte stub |
| Europe | 1Info regulated filings | https://www.1info.it/PORTALE1INFO#comunicati | JS shell on HTTP; wait past the spinner; COMUNICATI – CONTENUTO REGOLAMENTATO |
| Europe | EQS ad-hoc list | https://www.eqs-news.com/ → click **AD-HOC** | Filter is client-side (URL doesn't change); cookie dialog → **Necessary cookies only** |
| US (open + midday) | Barchart % advances / declines (regular hours; pre-market table dropped 2026-11-04) | https://www.barchart.com/stocks/performance/percent-change/advances and https://www.barchart.com/stocks/performance/percent-change/declines | HTTP 202 empty body |
| ASX | Market Index highest turnover | https://www.marketindex.com.au/scans/highest-turnover | JS (quoteapi); tick the Cloudflare checkbox if shown |
| ASX | Market Index unusual volume | https://www.marketindex.com.au/scans/unusual-volume | JS; end-of-day snapshot (prior close) all session, verified 2026-10-20, so it is not stale (see ASX skill) |
| ASX | Market Index gap-up / gap-down (optional) | https://www.marketindex.com.au/scans/gap-up and https://www.marketindex.com.au/scans/gap-down | JS; end-of-day snapshot (prior close), so take intraday gaps from the TradingView `gap` column |
| ASX | Stockhead (Morning Feed / Lunch Wrap / Closing Bell) | RSS https://stockhead.com.au/feed/ ; browser https://stockhead.com.au/ | Try the RSS first; on 403 or any block, open stockhead.com.au in the browser inside the run and read the latest wrap (added 2026-10-19, Hypnotoad). Skip only after the browser retry fails. |
| Taiwan | MOPS live material information (即時重大訊息) | https://mops.twse.com.tw/mops/#/web/t05sr01_1 | JS app (added 2026-11-30, Hypnotoad). Open: prior day 13:30+ and pre-open rows → overnight_carry. Midday: today's rows since 09:00 before tiering. openapi t187ap04_L is not same-day. |
| Taiwan | CMoney buzz feed (**optional**) | https://www.cmoney.tw/forum/popular/buzz?tab=popular | Post feed, not a ranking; skip silently without a browser (no ⚠️). CMoney **rank** pages are HTTP (not on this list). |
| Tokyo | Minkabu price-rise ranking (**backup only**, when Kabutan or Yahoo JP fails/geo-blocks) | https://minkabu.jp/financial_item_ranking/rise | Human-verification click may appear; 20 rows/page |

Not on this list (keep **HTTP first, browser on failure**): lse.co.uk pages, NewsWeb Oslo (Oslo Børs newsreader API works), Nasdaq Nordic, onvista agentur-meldungen, FinanzNachrichten ad-hoc (RSS + HTML), ARIVA ad-hocs, eMarket Storage, Teleborsa, EQS general feed, Kabutan, TDnet dated day-lists (`I_list_00N_YYYYMMDD`; see Tokyo skill — `I_main_00` is a shell only), CMoney rank pages (HTTP 200 full tables), MOPS t05st02/ezsearch (legacy), TPEx (hard Cloudflare block since 2026-11-25 even in the browser — one try, record Ray ID, label RelVol stale), Wantgoo, Market Index top-gainers / top-losers / trading-halts (HTML has the tables).

Rules:
1. **No plain fetch first** for the pages above. Don't log an HTTP 403/202/shell for them as a finding.
2. **The agent with the desktop does the browser steps.** A headless helper or executor never marks these `skipped`. It hands them back as `needs_browser: [{url, why}]`, and the desktop agent opens them before the digest and chat are finalised.
3. **Tool fallback:** if Playwright/CDP tools fail (`attach_blocked`, locked profile, timeout), switch to **Computer** actions (screenshot / click / address bar; if the address bar drops leading characters, type leading spaces first) and **retry once**.
4. **Only then**, if it still fails, write `⚠️ Skipped: <source> — <reason>` as the last line of the chat brief **and** into the digest file (see Mandatory browser steps). Source health row = `skipped` with the same reason.
5. `shared-research/run-coverage/check_runs.py` flags any Source-health skip/block row or `⚠️ Skipped` line that names these sources.

## Sourced numbers & corrections (locked 2026-10-18, Hypnotoad)
- **Every number in the chat brief** must trace to a named source row in the digest file: price, % move, turnover, RVol, index level or points, FX, and guidance or earnings figures (a tier-table row with its source/as-of, or a Source health / market-colour line naming the source). If it can't be traced, label it `(unverified)` in chat and file, or drop it. Never write index moves or levels from memory or from an unnamed headline.
- **Intraday dollar-volume sanity check:** when $vol or RVol come from summed intraday bars (e.g. Yahoo 5m/30m), compare the summed bar volume with the quote or daily-bar session volume for every Tier A name and at least 3 large caps. If they differ by **more than 2×** either way, use the quote or daily volume, record `intraday bars rejected (Nx vs quote)` in Source health, and never publish the bar-sum figure.
- **Corrections:** when a later run or chat finds a wrong figure, append `## Correction (YYYY-MM-DD)` to the **original** digest file. State what was wrong, the corrected value or `unverified`, and the source. Don't silently rewrite the old table. Mention the correction once in that market's next chat brief.

## MIDDAY mode (locked 2026-10-18, Hypnotoad)
A `midday` run is a **delta on today's open file**, not a rebuild.
1. Load today's `{market}-in-play/YYYY-MM-DD-open.md`. If it's missing, run a normal full scan and note `open file missing` in Source health.
2. **Recheck the open's names** (A / Soft-A / TECH_WATCH / material C): current price and % move, session turnover and RVol against the **midday** floors, and any **new** news since the open. Label each one holding / faded / reversed / new catalyst.
3. **Add only NEW names:** movers that clear the midday floors and weren't in the open file, plus filings or announcements published since the open run time.
4. **Locked catalyst sources still run, scoped to since-open:** Poland ESPI dual-source plus the n8n ESPI file, Investegate/RNS, EQS / FinanzNachrichten / ARIVA ad-hoc, TDnet dated day-lists, MOPS, ASX announcements, EDGAR/halts. Browser-only pages still apply where the market skill uses them at midday.
5. **No full annex rebuild:** no Overnight → open annex, no PM-gap annex, no repeated Tier B / C tables, no full secondary-country or StockTwits annexes. For unchanged rows, write `see open file`. The Source health table lists only the sources hit in this run.
6. **Target ≤ about half the open file's length** (lines). If it runs over, cut annexes first, never Tier A / Soft-A rows.
7. Chat rules are unchanged (actionable only). Lead with what changed since the open.

## 1) Normalize → merge → rank (required)

Every source has a different shape. **Never** publish separate per-site lists as the digest.

### Common candidate row

```text
ticker, venue, instrument_type, last, chg_pct, dollar_vol, rvol,
catalyst, catalyst_time, flags, source, asof, tier
```

`flags` examples: `LIMIT_UP`, `TOB_GAP`, `BUYOUT_NEAR`, `DILUTION`, `HALT`, `ADR`, `ETF`, `FUND_WRAPPER`, `SOFT_A`, `TECH_WATCH`.

### Steps

1. Ingest → 2. Dedupe → 3. Classify (market skill) → 4. Attach catalysts → 5. Floors + special rules → 6. **Tier** → 7. Sort by market dollar-vol desc → 8. Emit one digest + annexes.

### Tiers (including Soft-A)

| Tier | Meaning |
|------|---------|
| **A** | Liquidity floors + **elevated RVol** (when that market requires it) + **material same-session catalyst** |
| **Soft-A** | Liquidity floors + **high-material same-session catalyst** + **soft / missing RVol** — so big news (e.g. Chubu misconduct, Otsuka Ph3) is not buried only in B. Tag `SOFT_A`. Sort Soft-A **after** hard A, **before** TECH_WATCH, still by dollar-vol within Soft-A. Soft-A **requires a concrete catalyst**; tape alone is TECH_WATCH/B. Soft-A/A chat must show the catalyst (Taiwan Soft-A/A tables: **Catalyst** column). |
| **TECH_WATCH** | Liquidity floors + day-move/gap soft trigger + strong absolute turnover, **soft RVol (~1–2×)** and **no** same-session catalyst — technical Soft-B (EP / bounce / HTF). Tag `TECH_WATCH`. Sort after Soft-A, before B. Used on ASX / US / Tokyo / Taiwan / **Europe**. |
| **B** | Liquidity + move / unusual volume; no (or weak) same-session PS |
| **C** | Halt / stop / SQ / fresh wide-spread deal / overnight gap watch |

Markets that **omit RVol as a hard gate** (e.g. US open): treat strong catalyst + liquidity as **A** (not Soft-A) when RVol is simply unavailable; use Soft-A when RVol is **known soft** but catalyst is high.

## 2) Fetch-fail → headed browser fallback

**Order:** prefer **Yahoo (`/home/box/venvs/market-data`) + HTTP** first; TradingView MCP only for gaps (see 2b-0). Headed browser only for a **blocked / empty-shell** URL. **Do not** browser-retry (or open headed browser) when HTTP already returned usable content for that URL.

1. Try HTTP fetch / API (and TradingView MCP where the market skill says).
2. On **403 / 409 / 422 / CF / WAF / empty shell / tiny JS-only shell / CAPTCHA** → headed browser for **that URL only**.
3. **Empty or tiny JS shells count as fail** — browser is **required** before marking `blocked`. Do not mark `blocked` on HTTP-empty alone unless the headed browser attempt also fails.
4. Never block the whole digest on one source — record in Source health.
5. Known-fragile sources (named in the market skill) still get **HTTP first**; escalate to headed browser only when that HTTP attempt is blocked or empty — never browser-first when HTTP already ok.

## 2b-0) TradingView DAILY CAP — Yahoo first (locked 2026-11-18, overrides 2b below)

Since 2026-11-17 the official TradingView MCP has a shared daily cap (~50 calls per UTC day, resets 07:00 BKK). TradingView Local counts against the same cap. Technical owns most of it.
- **Yahoo first** (`/home/box/venvs/market-data`, yfinance) for quotes, % change, turnover, volume/RVol, prior closes, plus the market's HTML movers/exchange sources.
- TradingView MCP **only** for what Yahoo can't give, **≤1–2 calls per slot** (e.g. one `get_symbol_data_batch`). No `run_screener` storms, no per-symbol fan-out.
- **Never** use TradingView Local as a workaround.
- On `TOOL_QUOTA_EXCEEDED`: stop TV, finish on Yahoo + HTTP, mark the run **partial** in Source health (one line; not a ⚠️ unless the digest truly lacks data).
- Log calls: `python3 /home/box/agent-data/technical-focus/bin/tv_quota.py add N --job <routine-id>`; check with `... tv_quota.py status` before calling TV.

## 2b) TradingView MCP request budget (shared; superseded by 2b-0 caps)

Working budget (user-observed / treat as hard ceilings for SIP digests): **~20 MCP calls/min**, **~200/hour**. Every `run_screener`, `get_symbol_data`, `get_symbol_data_batch`, `get_news`, `get_ohlcv`, `search_symbols`, etc. counts as **one** call. Stay well under the minute cap so a 429 does not strand the rest of the slot.

### Merge first (required)

| Need | Do this | Not this |
|------|---------|----------|
| Movers discovery | **One** `run_screener` for the slot’s **primary** market *or* HTML movers seed (no MCP). Multi-country Europe → **HTML-first** for secondary venues; never N× country `run_screener`. | Per-country screener storm (UK+DE+FR+NL+PL+NO = 6 calls before quotes) |
| Quotes / RVol / turnover | **One** `get_symbol_data_batch` (≤**50** symbols, `EXCHANGE:TICKER`, deduped) with the columns you need | Serial `get_symbol_data` for each ticker |
| Catalysts from TV | `get_news` only for **top floor-cleared** candidates (cap ~**5–8**); prefer local RNS/OAM/8-K/TDnet/MOPS first | `get_news` on every mover / HTML seed row |
| Screener empty / 429 | Stop screener; HTML ticker seed → **one** batch quote call | Retry screener, hit `scanner.tradingview.com` directly, or fan out per-symbol quotes |

### Slot budget (soft targets)

Aim for **≤12–15** TradingView MCP calls per SIP digest slot:

1. **0–1×** `run_screener` (primary market only; skip entirely if HTML movers + local lists are enough).
2. **1×** `get_symbol_data_batch` for the merged candidate set (split into a second batch only if >50 symbols — rare; prefer trimming to ~20–30 floor-cleared names first).
3. **0–8×** `get_news` (tier A/Soft-A / material C candidates only).
4. **0–N×** `get_symbol_data` **only** for symbols missing from batch (`missing` list or batch wholesale fail) — hard cap **≤10** serial; prefer Yahoo/local quote confirm instead of burning the minute budget.
5. Avoid `get_ohlcv` / `search_symbols` in the hot path unless one symbol truly needs it.

If approaching ~15 calls in the first minute: **stop TV MCP**, finish with HTML + market-specific HTTP/browser sources.

### On HTTP 429

1. **STOP** all further `run_screener` (and do not call `scanner.tradingview.com` directly — same pool).
2. Do **not** retry the failing tool in a tight loop.
3. Continue digest: HTML movers + batch/quotes already in hand + local catalysts.
4. Log **once** in Source health (`blocked` / 429). Remaining `get_news` / batch may still be tried **sparingly** if the 429 was screener-only; if batch/news also 429, drop TV for the rest of the slot.

### Batch hygiene

- Symbols must be routable `EXCHANGE:TICKER` (e.g. `LSE:LPP`, `XETR:WAF`, `GPW:LPP`, `TSE:7203`, `ASX:BHP`, `NASDAQ:AAPL`). Wrong venue → batch `missing` / “Quote data not found”.
- One column list covering: last, change %, volume / value traded, market cap, relative volume (or market equivalent) — **do not** re-fetch the same symbols for extra columns.
- Deduplicate before the call.

### Anti-patterns

- Six Europe country `run_screener` calls in one open
- Serial `get_symbol_data` after a failed batch without fixing symbol format / trying one corrected batch
- `get_news` for every HTML gainer
- Treating “prefer one screener for core markets” as “one screener **per** core market”


## 3) After-close → next-open annex

- Midday/manual/EOD: after-close / AH / PTS high-material → Tier C + **`overnight_carry`**.
- Next `open`: load prior `overnight_carry` into Overnight → open annex; re-check; promote only if floors + tape clear.
- TOB/buyout near-offer rules still win (no chase).
- **BUYOUT_NEAR chat cap:** same ticker may be **material C / chatted at most twice** across digests for that market unless a **new** deal event (raised/competing bid, break, squeeze-out) resets it. Past the cap → file annex only, not chat.
- **Fund wrappers:** never promote investment trusts / “… Trust plc” / closed-ended funds / listed open-ended fund wrappers to A / Soft-A / TECH_WATCH / B / **material C chat** (Europe hard rule; other markets apply when the name is clearly a fund wrapper) — **including when suspended**. Tag `FUND_WRAPPER` and drop.
- **STALE_HALT (Europe):** unchanged suspension past ~**5 trading sessions** (or ~2 weeks) → file annex / overnight_carry only, **not** material C for chat; reset on reinstatement RNS or other new event. Fresh halt day-of + ~1–2 sessions may still chat if liquid.

## 4) Source health (required table)

Every digest file **must** include:

```markdown
## Source health
| Source | Status | Notes |
|--------|--------|-------|
| … | ok / blocked / browser / skipped | e.g. HTTP 403, WAF, empty table |
```

Status values: `ok` | `blocked` | `browser` | `skipped`. One row per attempted source.

## 5) Chat vs file (stricter)

**Always** write the dated digest file (including holiday skips and empty runs).

**Chat only when actionable:**
- Any **Tier A** or **Soft-A** name, **or**
- **Material TECH_WATCH** (midday/manual when turnover clears midday-scale floor; open only if already midday-scale), **or**
- **Material Tier C** gap/halt watch (fresh wide-spread deal, LIMIT_UP/DOWN with size, **fresh** halt resume risk within STALE_HALT window, overnight_carry that still matters; **BUYOUT_NEAR only within the 2-chat cap**; never FUND_WRAPPER or STALE_HALT)

Otherwise: **quiet in chat** (no “nothing in play” filler).

**TECH_WATCH chat layout (locked 2026-09-25):** In **bullet-list** markets (US / ASX / Europe / Tokyo), put **each TECH_WATCH ticker on its own line** (same bullet style as A / Soft-A). Do **not** pack several names onto one line joined by `|`, `·`, commas, or similar. Taiwan already uses one table row per ticker — keep that; do not collapse TECH_WATCH into a single pipe-joined row.

Manual user-requested test runs may always chat a short summary even if empty.

**Europe Poland ESPI (locked 2026-10-07):** GPW is **core**. Every Europe `open`/`midday` must dual-source ESPI — Biznesradar `temat/76,espi-ebi` + wyniki `temat/6,wyniki-spolek` **and** Bankier `gielda/wiadomosci/komunikaty-spolek` (not the dead Biznesradar `/news/2`). Merge ESPI tickers before floors; overnight/after-close ESPI → `overnight_carry` into next open; for floor-cleared GPW movers still missing a why-line, hit Biznesradar/Bankier ticker pages. Never mark Poland “quiet / no ESPI hits” from one thin feed. Source health rows for both feeds; `ok` only when filings were parsed+merged. See [Europe stocks in play](sand-workflow:europe-stocks-in-play).

**Europe UK LSE supplements (locked 2026-09-25; ticker-news add 2026-09-28):** Harden `lse.co.uk` risers/fallers with **|chg| ≥ ~5%** and **trades ≥ 100** (prefer ≥ ~1,000); add `https://www.lse.co.uk/chat/hot-topics.html` as Pass-1 **seed only** (`CHAT_HEAT` — never sole Soft-A/A catalyst). **LSE only:** after floors, for LSE movers with no Investegate/`COMPANY_RNS`, fetch `https://www.lse.co.uk/news/{TICKER}/` (cap ~12–15 by EUR turnover); tag same-session ticker-linked wires as `SECTOR_WIRE` (Soft-A when concrete named event + soft RVol; never Tier A; quote the event in the why-line — no vague “sector colour”). Do **not** apply to non-LSE venues. See [Europe stocks in play](sand-workflow:europe-stocks-in-play).

**Tokyo chat cross-market note:** Tokyo SIP **chat** uses **English** company names + English catalyst one-liners (tickers/format unchanged). Dated files may keep Japanese source wording. See [Tokyo stocks in play](sand-workflow:tokyo-stocks-in-play) Output.

**Taiwan chat cross-market note:** Taiwan SIP chat briefs use a **markdown table** — put the **tier once above** each table (no Tier column). **Soft-A / A** columns: `Ticker | Company | Move | RelVol | Turnover | Catalyst` (Catalyst required — Soft-A without a concrete catalyst is not Soft-A). **TECH_WATCH / B / C**: `Ticker | Company | Move | RelVol | Turnover`. **US$ turnover only** (convert via session TWDUSD; file may keep TWD), **no `~` tilde** (round instead), ticker display **bare 4-digit for TWSE** / **`XXXX.TPEX` for TPEx** (Yahoo `.TW`/`.TWO` stay internal). **Copy each ticker exactly as written in the digest file:** never strip `.TPEX` (or any `.TW` suffix the file shows) when the brief is written or rephrased (locked 2026-10-18; 10-16 chat dropped it on 1815/4939). See [Taiwan stocks in play](sand-workflow:taiwan-stocks-in-play) Output.

## 5b) StockTwits enrichment (US SIP + Finviz merge)

When `user-StockTwits` is connected: **US** SIP digests enrich Tier A / Soft-A / material TECH_WATCH via MCP pulse (see [US stocks in play](sand-workflow:us-stocks-in-play)); Finviz merge enriches full-overlap + ≥3 hits (see [Finviz screener merge](sand-workflow:finviz-screener-merge)). Not a discovery source. Portfolio keeps standing-watchlist StockTwits product. Never browser-crawl StockTwits when MCP works. Non-US SIP markets: skip unless a US-listed ADR/ticker is explicitly in the digest.

## 6) Realtime data (optional polish)

- **Finviz free (~1 min delay)** is enough for digests — do **not** require Finviz Elite.
- **Barchart** / other RT feeds: use when available (often browser); never block the digest on paid RT.


## 7) Fuel log (required after every digest run)

Before ending the run, append **one** JSONL line to `/home/box/usage-logs/jobs.jsonl` (create parent dirs if needed). Do not start a new turn just to log; do not message other agents about it.

```json
{"ts_bkk":"YYYY-MM-DDTHH:MM:SS+07:00","agent":"Fundamental","kind":"routine","name":"<market> stocks in play <slot>","class":"L","notes":"optional"}
```

Use Asia/Bangkok timestamp. `class` is usually **L** for these digests (browser/multi-step); **S** for a file-only holiday stub (locked 2026-10-18). `kind` is `routine` for scheduled fires, `manual` for user-requested re-runs.

## Anti-patterns

- Ranking per-site lists without merge
- Silent empty catalysts / OAM when a browser would unblock (marking `blocked` on empty/tiny JS shell without a browser attempt)
- Browser-retrying or browser-first when HTTP already returned usable content for that URL
- Retrying TradingView `run_screener` (or direct scanner.tradingview.com) after HTTP 429
- Fan-out `run_screener` once per country (Europe multi-market) under a shared ~20/min budget
- Europe: marking Poland/Biznesradar ESPI ok from a single thin feed (or dead `/news/2`) without Bankier backup
- Europe: skipping overnight GPW ESPI carry into the next open
- Serial `get_symbol_data` for dozens of names when `get_symbol_data_batch` (≤50) would cover them
- `get_news` on every HTML mover instead of top floor-cleared candidates only
- Forgetting overnight carry after a big AH print
- Chatting empty holiday / empty-tape noise
- Requiring Elite/paid RT for a routine digest
- Burying high-catalyst soft-RVol names only in Tier B when Soft-A fits
- Plain-fetching a Browser-only source first, or a headless helper marking one `skipped` instead of handing it back
- Chat numbers with no source row in the file; publishing summed intraday-bar volume that is >2× off the quote/daily volume
- Fixing a wrong figure only in chat (no `## Correction (date)` in the original file)
- Rebuilding every annex at `midday` instead of the MIDDAY delta

## Source value review (2026-11-30, Hypnotoad-approved)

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

