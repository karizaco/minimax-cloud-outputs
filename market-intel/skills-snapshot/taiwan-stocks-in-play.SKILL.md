---
name: Taiwan stocks in play
description: >-
  Use this when scanning or digesting Taiwan (TWSE + TPEx) stocks in play —
  gaps, unusual volume, breakouts, limit-up/down, MOPS catalysts, CMoney
  ranks/buzz, or weekday open/midday mover digests.
---
# Taiwan stocks in play

Use this when scanning or digesting Taiwanese equities on **TWSE (上市)** and **TPEx 上櫃 (櫃買)** that are actionable right now (gaps, unusual volume, breakouts, 漲停/跌停, material MOPS, disclosure halts) — including weekday open (~09:20) and midday (~11:45) Asia/Taipei digests. Same template as ASX / Tokyo / Europe / US stocks in play, adapted for Taiwan.

Finviz does **not** cover TWSE/TPEx primary listings for this routine.

## Shared pipeline

Always run [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline) **after** gathering sources and **before** writing the dated digest. That pipeline covers **Soft-A** tiering, **holiday skip** (before any movers scrape), Source health **table**, overnight carry, fetch→browser fallback, and **stricter chat** (A / Soft-A / material TECH_WATCH / material C).

- **Holiday skip first:** if TWSE/TPEx cash equities are fully closed for the slot date, write a short holiday-skipped file, do not chat (unless a manual test), and stop — no scan.
- **Normalize → merge → rank** into one digest (never publish separate per-site lists). Tiers: **A → Soft-A → TECH_WATCH → B → C**.
- **Fetch-fail → headed browser** for that blocked URL only; mark failed sources and continue.
- **After-close → next-open:** write `overnight_carry` when material catalysts print after the cash close (evening MOPS); on the next `open` slot, load the prior digest’s `overnight_carry` into an Overnight → open annex.
- Include a **Source health table** (not a single line) in every digest file — one row per attempted source (`ok` | `blocked` | `browser` | `skipped`).
- Market **公開收購 / TOB near-offer rules still win** over generic overnight carry — do not treat near-offer tenders as a chase.

## Mandatory browser steps (pointer, locked 2026-10-18)
Follow the pipeline's **Mandatory browser steps**, **Browser-only sources (locked 2026-10-18)** and Cloudflare rule in [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline). They cover no plain fetch first for browser-only pages, the desktop agent doing browser steps (headless helpers hand them back and never skip), Playwright/CDP failure → Computer actions plus one retry, and the `⚠️ Skipped:` line in **both** the chat brief and the digest file.
Taiwan has no browser-only pages today. MOPS, TPEx, Wantgoo and TradingView stay HTTP first, then browser on block/CAPTCHA.


## TradingView MCP rate-limit

When using **`user-TradingView Local`**, follow [Stocks in play pipeline](sand-workflow:stocks-in-play-pipeline) §2b request budget (~**20 calls/min**, ~**200/hour**):

1. Prefer **one** `run_screener` for this market’s core movers universe — or HTML movers seed with **no** screener if local lists already cover discovery.
2. On **HTTP 429** or empty screener: **STOP** further `run_screener` retries. Do **not** also hit `scanner.tradingview.com` directly.
3. Quotes: **one** `get_symbol_data_batch` (≤50, `EXCHANGE:TICKER`) on the merged candidate set → serial `get_symbol_data` only for batch `missing` / hard fail (cap ≤10); prefer Yahoo/local confirm.
4. `get_news` only for top floor-cleared candidates (cap ~5–8); local catalysts first when available.
5. Soft target **≤12–15** TV MCP calls per digest slot. Log 429 once in Source health; continue with HTML movers + market-specific sources.


## Universe

**Include:**
- **TWSE 上市** common shares — Yahoo suffix `.TW` (e.g. `2330.TW`) = TWSE
- **TPEx 上櫃** common shares — Yahoo suffix `.TWO` (e.g. `6488.TWO`) = TPEx/TPEX

**Internal quote symbols** may stay Yahoo `.TW` / `.TWO`. **Human-facing ticker display** (chat briefs and prefer same in digest tables’ ticker column):

| Board | Yahoo | Chat / digest ticker display |
|-------|-------|------------------------------|
| TWSE 上市 | `.TW` | **Bare 4-digit only** (e.g. `3037`) — skip `.TW` / TWSE suffix |
| TPEx 上櫃 | `.TWO` | **`XXXX.TPEX`** (e.g. `6488.TPEX`) — use `.TPEX`, not `.TWO` |

### Company names (required)

In **chat briefs and digest tables**, always show an **English name or English transcription** with every Taiwanese company — not Chinese-only.

**Chat Company column:** `English (中文)` when Chinese is available, e.g. `Unimicron (欣興)`. English alone is OK when Chinese is missing.
Sources for English: Yahoo / TradingView / company IR / TWSE English short name. If only Chinese is available from a source, look up or romanize once before publishing (pinyin / common market romanization is OK when no official English short name is found). Never leave a chat cell/line as code + Chinese alone.

**Exclude:**
- **興櫃 Emerging** (default — thinner / negotiated; override only with user policy + tighter floors)
- ETFs / ETNs / leveraged / inverse (often `00xx` / `00xxx`, names with 正2 / 反1)
- Warrants 權證, subscription rights, preferred / non-common
- Thin TDRs (`*-DR`) and foreign secondary listings unless floors + policy override
- Innovation / special boards unless policy override

## Noise filters

- Prefer **成交金額 (TWD session turnover)** over share 成交量 / 張 — pennies and ETFs distort share volume. Note: 1 張 = 1,000 shares.
- Drop ETF / warrant / pref / 興櫃 / TDR rows from Yahoo / MoneyDJ / TradingView / CMoney mixes.
- 上櫃 allowed with the **same floors** as 上市.
- Intraday volatility interruption (±3.5% vs 5-min VWAP → short call auction) = soft watch, not a fillable LIMIT_UP alone.

## Definition

A stock is **in play** when there is a fresh, tradeable reason to look **now**: price/volume dislocation and/or material disclosure — not forum hype alone.

### Liquidity floor (required)

| Filter | Open ~09:20 Taipei | Midday ~11:45 Taipei |
|--------|--------------------|----------------------|
| Price | ≥ **NT$5** hard (NT$3 soft alert) | same |
| Market cap | ≥ **NT$1bn** *or* session turnover floor | same |
| Session turnover (成交金額) | ≥ **NT$30m** (~0.3億) | ≥ **NT$100m** (~1億) |

### Relative volume (first-class)

- Prefer RVol (vs ~10–20 day average) ≥ **1.5–2×**
- Pure technical (no material MOPS): require RVol ≥ **2×**
- Unusual-volume trigger: RVol ≥ **3×** and |chg%| ≥ **2%**
- Breakout confirmation: RVol ≥ ~**2×** plus turnover floor
- Hard **A** still expects elevated RVol with material catalyst; soft/missing RVol + high-material catalyst → **Soft-A** (not B-only)
- Tiering uses elevated RVol for hard A; **within-tier sort uses TWD turnover**, not RVol

### Triggers (≥1 after the floor)

| Trigger | Guidance |
|--------|----------|
| Gap | |open − prior close| / prior ≥ **4%** (soft ~3%; hard ~5%) |
| Day move | |chg%| ≥ **5%** with strong RVol; ≥ **8%** without (soft 4–5% + strong RVol OK) |
| Unusual volume | RVol ≥ **3×** and |chg%| ≥ **2%** |
| Breakout / breakdown | Day high/low vs prior range (e.g. 20D/55D) with RVol ≥ ~2× |
| Limit up / down | **Yes** if floors met — tag `LIMIT_UP` / `LIMIT_DOWN` (typical ±**10%** band) |
| Volatility interruption | Soft watch — not alone as a chase |
| Catalyst | Material MOPS 重大訊息 (see include/exclude) — **公開收購 has special rules below** |
| Disclosure halt / resume | Always candidate if liquid enough |
| Anticipation / attention | CMoney buzz / popular names often flag **breakout anticipation** or **hottest news → expected high RVol** — merge into the focus list, then **confirm** with floors + tape / MOPS before tiering |

### Catalyst include

Earnings / revenue surprises; guidance revisions; M&A (non-TOB or contested); offerings / buybacks (material); large contracts; misconduct / governance shocks; trading halt / resume around disclosure; other price-sensitive material information (MOPS).

### Catalyst exclude / down-rank

Routine holdings / shareholding notices; trivial IR calendar; pure admin; after-hours fixed-price (14:00–14:30) prints alone unless huge + news-driven. CMoney buzz without tape/MOPS confirmation → focus-list only, not auto Tier A.

### 公開收購 / TOB / tender offer rule

**公開收購 is not automatic “in play.”** Mature tenders near the bid are usually dead money (arb to offer, sideways).

| Situation | Treatment |
|-----------|-----------|
| Trading **near the offer** (typical: within ~a few % of TOB price) | **Exclude / down-rank** — not Tier A / Soft-A / B chase |
| **Fresh** TOB print with **large discount to offer** (e.g. close well below bid; gap toward offer) | **Tier C gap/halt watch only** — tag `TOB_GAP`; event/gap risk, not momentum |
| Contested / raised / competing bid with live tape dislocation | May note in C (or B only if independent RVol + liquidity + *non-arb* move); never treat “TOB = buy” |

Never promote a TOB name to Tier A or Soft-A solely because a tender was announced. MOPS tender / material-info categories are the primary flag source.

### Ranking and sort

1. Tier **A** → **Soft-A** → **TECH_WATCH** → **B** → **C**:
   - **A** — liquidity + **elevated RVol** + material same-session catalyst
   - **Soft-A** — liquidity + **high-material same-session catalyst** + **soft / missing RVol**. Tag `SOFT_A`. Sort Soft-A **after** hard A, **before** TECH_WATCH, by TWD turnover within Soft-A. Soft-A **requires a concrete catalyst** (named MOPS/deal/event or earnings metrics) — tape alone is not Soft-A (use TECH_WATCH/B).
   - **TECH_WATCH** — liquid technical Soft-B (see TECH_WATCH section); tag `TECH_WATCH`
   - **B** — liquidity + RVol/move; no (or weak) same-session PS
   - **C** — halt / LIMIT_UP/DOWN watch / fresh-TOB gap watch
2. Within tier: **TWD session turnover descending**.
3. Cap ~**8–10** names (+ short halt/limit/TOB-gap watch). Tag board (TWSE/TPEx) and flags (`LIMIT_UP`, `TOB_GAP`, `SOFT_A`, `CMONEY_BUZZ`, etc.).


### TECH_WATCH tier (technical Soft-B)

Between Soft-A and B. For liquid technical setups that fail a hard pure-technical RVol bar but clearly trade on size (continuation / episodic pivot, bottom bounce, HTF breakout, unusual strength without fresh catalyst).

**Eligibility (all required):**
- Liquidity floors for the slot (open NT$30m / midday NT$100m; price ≥ NT$5; mcap ≥ NT$1bn or turnover floor)
- Day-move or gap meets soft guidance for this market
- Session turnover ≥ the slot’s turnover floor (prefer well above floor) — prefer **TWD 成交金額**
- Soft / missing RVol or roughly **1.0–2.0×** (if RVol ≥ **2×** with no catalyst → prefer Tier **B**)
- No same-session catalyst required
- Tag `TECH_WATCH`

**Sort:** after Soft-A, before B, by session turnover descending.

**Chat:** include **material TECH_WATCH** on `midday` / `manual` when turnover clearly clears the midday-scale floor; on `open`, only if turnover already looks midday-scale.


### Anticipation watch — multi-day ±10% LU ladder

Taiwan often prints **day‑1–2 thin-volume limit-up** (gap ~10%, tiny 成交金額, locked), then **day‑3–5** opens with a smaller gap (or inside the band) and **real volume**.

- **Day‑1–2 thin LU:** put on an **`LU_CHAIN` / anticipation watchlist** (CMoney buzz, prior soft LU days, theme cluster). Tag `LU_CHAIN`. **Do not chase** as A/Soft-A/TECH_WATCH/B solely on first thin LU.
- **Day‑3–5 volume break:** when turnover clears the slot floor and tape is tradeable → promote to **TECH_WATCH** or **B** as rules allow.
- Soft-A only with material same-session MOPS — ladder continuation alone is technical.

### High-turnover / low-% soft watch

Names like mega 成交金額 leaders with only ~1–3% day move (e.g. 6147-style) fail day-move / unusual-volume triggers. Record in a short **`HIGH_TURN_WATCH`** focus line when session turnover is top-of-tape (roughly multi‑十億 TWD) even if |chg%| is soft — **focus only**, not auto A/B. Re-check at midday for breakout continuation.

## Persistence

Save every run to:

`/home/box/taiwan-in-play/YYYY-MM-DD-<slot>.md`

**Guarantee both weekday slots write a dated file** (`open` ~09:20 and `midday` ~11:45) even on quiet tape or holiday-skip stubs — never skip a slot silently (yesterday gaps break overnight_carry / halt chains).

- `<slot>` = `open` (~09:20), `midday` (~11:45), or `manual`
- Include: run time Asia/Taipei, session state, sort note, tier tables (ticker display as bare / `.TPEX`, **English name**, board, price NT$, chg%, RVol, mcap, TWD turnover, trigger, why), halt/limit/TOB-gap watch, **Source health table** (incl. FX rate when chat US$ conversion used), sources
- When after-close / evening MOPS material catalysts exist, require an **`overnight_carry`** section: ticker, headline, why it matters for the **next open** (still apply TOB rule)
- On the **`open`** slot: load the prior digest’s `overnight_carry` (if present) into an **Overnight → open annex**; re-check gap/halt/liquidity at the open; promote to A / Soft-A / TECH_WATCH / B only if floors + tape still clear; clear stale carry older than ~1 session unless still halted / gap unfinished
- **Chat only if** any Tier **A** or **Soft-A**, **material TECH_WATCH** (keep in chat — soft-RVol ±10% size is the job of this tier), or **material Tier C** (LIMIT_UP/DOWN with size, halt resume, fresh TOB_GAP, overnight_carry that still matters). Manual / user-requested test runs may always chat a short summary. Quiet chat on empty tape / holiday skip — still write the dated file.

## Source stack

For each source: try HTTP fetch / API first; **if fetch blocked (403 / Cloudflare / WAF / empty shell / tiny JS-only shell / CAPTCHA) → open that URL only in the headed desktop browser**, scrape what you need, continue. **Empty/tiny JS shells count as fail** — browser required before `blocked`. Prefer / require browser for known-fragile sources (**TradingView CAPTCHA**, **MOPS JS shells**, **Wantgoo Cloudflare**). Do not block the whole digest on one dead source — mark it in the Source health table and move on.

### Pass 1 — Movers (price / turnover)

1. **Yahoo 股市 TW** (primary, fetch-friendly):  
   `https://tw.stock.yahoo.com/rank/{change-up|change-down|turnover|volume}?exchange=TAI` (上市)  
   and `?exchange=TWO` or `?exchange=OTC` (上櫃)  
   Prefer **turnover** ranks; filter ETF/warrant/pref.
2. **CMoney 股市爆料同學會 ranks** (required merge sources — fetch-friendly):  
   - 漲幅: `https://www.cmoney.tw/forum/stock/rank/change-up`  
   - 成交金額 上市: `https://www.cmoney.tw/forum/stock/rank/turnover?market=listed`  
   - Also check OTC / 上櫃 turnover variants if linked on-site (`market=` params)  
   Tables include 張 + 成交金額(百萬) — convert 百萬→TWD for floors.  
   **HTTP is the required path (verified 2026-11-30: plain fetch HTTP 200, full 100-row tables, ~725 KB, not a JS shell).** Also fetch OTC turnover (`market=otc`). Never mark the rank pages `needs_browser` or hand them back; only a real HTTP error/empty table counts as a failure. Merge every rank row into the normalize→merge step — on 2026-11-30 they surfaced 6190 萬泰科 (+8.8%, US$42.9m, RVol 3.45×, Tier B) that the brief left out.
3. **MoneyDJ** (listed / OTC split):  
   `https://www.moneydj.com/Z/ZG/ZG.djhtm` — `a=A` 上市 %, `a=B` 上櫃 %, `a=cd` 成交值.
4. **TradingView Taiwan** (EN cross-check; MCP `run_screener` preferred — on 429 use HTML seed + batch/per-symbol fallback; **if HTML fetch blocked / CAPTCHA → browser that URL only**):  
   `https://www.tradingview.com/markets/stocks-taiwan/market-movers-gainers|losers|unusual-volume|active/`
5. **Wantgoo** (optional; often Cloudflare from datacenter):  
   `https://www.wantgoo.com/stock` — try fetch; on 403/CF → **headed browser that URL only**. Do not fail the digest if Wantgoo stays blocked.

### Pass 1b — Anticipation / attention (CMoney buzz)

**Optional, browser only:** `https://www.cmoney.tw/forum/popular/buzz?tab=popular` (`/forum/popular` redirects here). It is a feed of popular posts, not a ticker ranking, and a plain fetch times out. Open it in the browser only when the run has a browser; otherwise skip it silently (no ⚠️ — sentiment can't move a tier). The CMoney **rank** pages above are the required CMoney source. Useful extracts: index-change / MSCI add-delete topics (why-lines), trading-resumption / halt chatter (carry), crowd-named tickers (focus list only).

Use for names the crowd is discussing as **breakout anticipation** setups or **hottest news → expected high RVol today/soon**. Pull mentioned tickers into the focus list, tag `CMONEY_BUZZ`, then confirm with Pass 2 floors/RVol/tape and Pass 3 MOPS before assigning A / Soft-A / TECH_WATCH / B. Buzz alone never promotes a name past focus-list / soft watch.

### Pass 2 — Confirm

Yahoo chart / quote for `XXXX.TW` / `XXXX.TWO` (gap%, RVol, 成交金額). Prefer TWD turnover for ranking. Optional TWSE `MI_INDEX` JSON on trade dates for EOD cross-check. Re-check CMoney buzz names here for real RVol vs hype.

### Pass 3 — Catalysts

- **MOPS live material information (same-day ground truth, locked 2026-11-30):** `https://mops.twse.com.tw/mops/#/web/t05sr01_1` (即時重大訊息, 全部公司 tab) — **browser required** (JS app; t05st02 ajax POST returns 「查無需求資料」 or times out over HTTP). Read every row for today's ROC date (e.g. 115/11/30), newest first; follow "load more" until the session window is covered.
  - **Open (~09:20 Taipei):** read the prior trading day's rows from 13:30 onward plus today's pre-open rows → `overnight_carry` (e.g. 2026-11-30 evening: 6274 台燿 land deal, 2344 華邦電 fab phase 2, 8087 halt from 12/1, 4174/7876 resume 12/1, buybacks).
  - **Midday (~11:45 Taipei):** read today's rows since 09:00 for every floor-cleared mover before tiering; a run without a browser hands this page back to the parent, and the **parent must open it** before posting (not optional).
  - Legacy: `https://mopsov.twse.com.tw/mops/web/t05st02` / `ezsearch` (fetch first, browser that URL on JS-empty).
- OpenAPI `https://openapi.twse.com.tw/v1/opendata/t187ap04_L` is **not a same-day source** (on 2026-11-30 at 20:12 Taipei it still held only 5 weekend 11/29 rows). Use it for prior-evening rows only; never treat it as "no same-day filings".
- Apply **公開收購 / TOB rule** when classifying tender-offer headlines
- CMoney buzz threads may surface the “why” for a name already on the mover list — still prefer MOPS as ground truth for material disclosure

### Pass 4 — Narrative (optional)

Anue / Cnyes — colour only; don’t block the digest.  
**Do not depend on:** Goodinfo (Cloudflare), Finviz for TW primaries. Wantgoo is optional browser-fallback only.

## Timing emphasis

- **Midday is first-class** (same importance as open): delayed LU climbs, volume-break day‑3–5 ladders, and TECH_WATCH often only clear after the open scrape.
- **~09:20 Asia/Taipei (`open`):** gaps, open drive, early 漲停/跌停, overnight MOPS, CMoney buzz overnight anticipation — lower turnover floor (NT$30m); pull prior `overnight_carry` into annex.
- `midday` runs use the pipeline's **MIDDAY mode** (delta on the open file, ≤ about half its length; locked 2026-10-18).
- **~11:45 Asia/Taipei (`midday`):** mid-session continuation (no lunch break), fresh intraday MOPS / buzz, **LU_CHAIN volume breaks**, **HIGH_TURN_WATCH** re-check — higher turnover (NT$100m); mandatory Soft-A / TECH_WATCH refresh; write `overnight_carry` when relevant.

TWSE/TPEx regular hours: **09:00–13:30** Asia/Taipei (continuous; closing call 13:25–13:30).

## Output

1. Write `/home/box/taiwan-in-play/YYYY-MM-DD-<slot>.md` (including **Source health table**; `overnight_carry` when after-close catalysts exist; Overnight → open annex on `open`; holiday-skipped stub when applicable). Digest file may keep **TWD** turnover for floors/ranking; record the session **TWDUSD** (or USD/TWD) FX rate used for chat conversion in Source health or a one-line FX note.
2. **Chat only if** Tier **A** / **Soft-A** / **material TECH_WATCH** / **material Tier C** (manual tests may always summarize). **Taiwan chat briefs use a markdown table** (not bullet name lists). **Do not** add a Tier column inside the table — put the tier once above each table.

- Put the **tier once above** each table (or section). Separate small tables per tier (A → Soft-A → TECH_WATCH → B → C) is preferred over one mega-table with a Tier column.
- **Soft-A and Tier A** tables **must** include a **Catalyst** column (short concrete one-liner: named MOPS/deal/event or earnings metrics — not a vague tag). Columns: **Ticker | Company | Move | RelVol | Turnover | Catalyst**. Soft-A without a concrete catalyst is **not** Soft-A (file as TECH_WATCH/B or drop).
- **TECH_WATCH / B / C:** keep **one table row per ticker** (never collapse several names into one pipe-joined chat line).
- **TECH_WATCH / B / C** tables stay **Ticker | Company | Move | RelVol | Turnover** (no Catalyst required).
- Example Soft-A shape:

```
Soft-A

| Ticker | Company | Move | RelVol | Turnover | Catalyst |
|--------|---------|------|--------|----------|----------|
| 3665 | BizLink (貿聯-KY) | +2% | 0.6× | US$165m | Overnight MOPS: Interplex Datacom acquisition close |
| 1101 | Taiwan Cement (台泥) | -2% | 0.3× | US$14m | Overnight MOPS: board OK on Europe cement equity deal |
```

- Example TECH_WATCH shape:

```
TECH_WATCH

| Ticker | Company | Move | RelVol | Turnover |
|--------|---------|------|--------|----------|
| 2454 | MediaTek (聯發科) | +8% | 0.7× | US$8.3bn |
| 6488.TPEX | GlobalWafers (環球晶) | +5% | 1.2× | US$2.6bn |
```

- **Ticker:** TWSE = bare 4-digit (`3037`); TPEx = `6488.TPEX` (never `.TWO` / bare-only for 上櫃 in chat). **Copy each ticker exactly as it appears in the digest file**, keeping `.TPEX` (and any `.TW` suffix the file shows) whenever the brief is written, shortened or rephrased (locked 2026-10-18; the 10-16 chat wrongly showed `1815`/`4939` for `1815.TPEX`/`4939.TPEX`).
- **Company:** English + Chinese in parentheses when available — `Unimicron (欣興)`
- **Move:** rounded percent — `+8%`, `+9.8%`, `-5%` — **no tilde `~`**
- **RelVol:** rounded multiple with × — `0.7×`, `1.2×` — **no tilde**
- **Turnover:** **US$ only** (label `US$…`), convert from TWD with that session’s TWDUSD/USD/TWD; round sensibly (`US$8.5bn`, `US$320m`). Never post TWD / NT$ turnover in chat.
- **Catalyst (A / Soft-A only):** concrete reason shown in the table cell — never leave blank.
- Within tier: rank by (TWD) session turnover desc before converting for display.
- Allow a short prose **header** (slot time + counts) and short **footer** (HIGH_TURN / notes) — names themselves are **table rows only**.
- **Ban `~` (wavy dash / approximate)** in Taiwan chat output. Round instead. Em dash is fine; tilde is not (not before %, RelVol, or turnover).
3. Stay quiet in chat if nothing actionable (and on holiday skip) — still save the dated file.

## Anti-patterns

- Finviz as primary Taiwan screen
- Including 興櫃 Emerging by default
- Treating every ±10% gainer under floors / tiny mcap as in play
- Treating every 公開收購 as Tier A / Soft-A / B chase
- Ranking by share volume / 張 instead of TWD turnover
- Trusting unfiltered Yahoo / CMoney ranks (ETF / 正2 / 反1 spam)
- Chat or digest lines with **Chinese-only** company labels (always include English / romanized name)
- Promoting a CMoney buzz name to Tier A / Soft-A / B **without** floors + tape (and preferably MOPS) confirmation
- Sorting by % change inside a tier instead of TWD turnover
- Burying high-catalyst soft-RVol names only in Tier B when Soft-A fits
- Chat-only delivery with a Source health **line** instead of a **table**, or chatting empty-tape / holiday noise
- Ranking Yahoo / MoneyDJ / CMoney lists side-by-side without normalize→merge
- Silent empty catalysts when MOPS / TradingView / Wantgoo need a browser (no browser attempt before `blocked`)
- Retrying TradingView `run_screener` (or direct scanner.tradingview.com) after HTTP 429
- Serial `get_symbol_data` for dozens of names when one `get_symbol_data_batch` (≤50) would cover them
- `get_news` on every mover instead of top floor-cleared candidates only
- Forgetting overnight carry on the morning open after evening MOPS
- Scanning through a full TWSE/TPEx holiday without the pipeline skip
- Depending on Goodinfo as a primary source
- Skipping CMoney change-up / turnover ranks (HTTP works) or marking them `needs_browser`
- Treating an empty t187ap04_L as "no same-day MOPS" instead of reading t05sr01_1 in the browser
- Publishing TPEx RelVol from a frozen 10-session average without labeling it stale (TPEx is a hard Cloudflare block for HTTP and the box browser since 2026-11-25, Ray a629bd6c8dda6b01); state the average's end date
- Dropping liquid technicals (soft RVol, large turnover) with no TECH_WATCH home
- Skipping a weekday open or midday file write (breaks carry / halt history)
- Chasing day‑1 thin limit-up as Soft-A/B without volume break
- Ignoring mega-turnover / low-% leaders with no HIGH_TURN_WATCH note
- Taiwan **chat** as bullet lists instead of the Ticker/Company/Move/RelVol/Turnover **markdown table**
- Putting a **Tier** column inside the Taiwan chat table — put tier **once above** the table instead
- Using `~` (tilde / approximate) in Taiwan chat for %, RelVol, or turnover — **round** instead
- Posting **TWD / NT$** turnover or volume in Taiwan chat (chat = **US$ only**; file may keep TWD)
- Chat ticker as `3037.TW` / `6488.TWO` — display **bare TWSE** / **`XXXX.TPEX`** for TPEx
- Soft-A / A chat rows with blank or missing **Catalyst** cells
- Soft-A promoted on tape alone with no concrete MOPS/deal/earnings reason
- Omitting the session FX rate note (Source health or one-line) when chat turnover is converted to US$
