# SIP skipped-source recheck — 2026-11-30

HTTP fetches run ~13:10–13:16 Europe/Budapest (CET, UTC+1). Taiwan/Tokyo/ASX cash already closed; Europe still open. Read-only; no skill/routine/SIP file changes.
Browser-pass notes from `/workspace/source-recheck/browser/` plus parent summary folded in below.
Scratch: `/workspace/source-recheck/`.

---

## 1. TPEx quotes / 10-session RelVol

**HTTP:** All 8 URLs HTTP 403 Cloudflare (~6,021 B “Attention Required!”), edge IAD, ~30–70 ms. Tried: `openapi/v1/tpex_mainboard_daily_close_quotes`, openapi root, `mopsfin_t187ap04_O`, `www/zh-tw/afterTrading/dailyQuotes` (2026/11/30 and 11/27, JSON), English dailyQuotes, `/www/zh-tw/afterTrading/otc`, old `stk_quote_result.php`.
**Browser:** also hard Cloudflare 403 (Ray a629bd6c8dda6b01). No data from either path.

**RelVol vs files:** Could not recompute a fresh 10-session average (hist still ends 2026-11-23; TWSE hist already has 11/24–11/27). File RelVol for the named TPEx names already equals session volume ÷ that stale 11/23 10-session average (verified against midday `cands.json` + `hist/tpexw-*.json`):

| Code | Name | Midday move | File RelVol | Midday US$ | Notes in file |
|------|------|-------------|-------------|------------|----------------|
| 3105 | WIN Semi | +9.9% LU | 0.79× | 382m | TECH_WATCH open → Tier C LU midday |
| 6274 | Taiwan Union | +6.7% | 1.44× | 421m | TECH_WATCH (closest to 1.5×) |
| 3491 | UMT | +9.8% LU | 1.44× | 194m | Tier C LU (also 1.44×) |
| 8299 | Phison | +9.8% LU | 0.71× | 187m | Tier C LU |
| 1815 | FFG Industrial | +9.7% LU | 0.42× | 157m | Tier C LU |
| 5274 | ASPEED | +10.0% LU | 0.63× | 108m | rest-of LU list |
| 6223 | MPI | +9.9% LU | 0.42× | 76m | rest-of LU |
| 6187 | All Ring | +10.0% LU | 1.05× | 60m | Tier C / rest-of |
| 8358 | Co-Tech | +10.0% LU | 0.41× | 58m | Tier C / rest-of |
| 3081 | LandMark | +9.7% LU | 0.29× | 45m | rest-of LU |
| 4979 | LuxNet | +9.8% LU | 0.73× | 40m | rest-of LU |
| 3529 | eMemory | +9.9% LU | 0.55× | 37m | rest-of LU |
| 3163 | Browave | +10.0% LU | 1.19× | 32m | rest-of LU |

Four sessions (11/24–11/27) are missing from the average. Without those volumes, no tier change can be demonstrated. Even on the stale averages the highest RelVols are 6274 and 3491 at **1.44×**, still under the 1.5–2× hard-A / 2× pure-technical bar. All of these were already tape-only (TECH_WATCH / LU C), not A/Soft-A.

**Unique items:** none (no fetch).
**Verdict: keep with conditions.** Required for official TPEx 10-session volume; both HTTP and browser are blocked today, so label TPEx RelVol stale and do not invent a new average. No evidence today that a fresh average would have changed a tier.

---

## 2. CMoney (buzz + ranks)

**HTTP:**
- `/forum/popular/buzz?tab=popular` — timeout (000, 30s, 0 B).
- Rank pages **HTTP 200**, full SSR tables (100 rows each), not a JS shell: change-up 730,530 B; turnover listed 724,642 B; turnover OTC 729,743 B.

**Browser:** `/forum/popular` is a **post feed**, not a ticker ranking. Tickers mentioned: 萬泰科, 敬鵬, 長榮, 彰源, 雷笛克, 群聯, 全友 2305 (resumes normal trading tomorrow), 中鼎, 大眾控 3701. Hot topic: MSCI adds 景碩 3189, 南電 8046, 台燿 6274; deletes 中租-KY 5871, 元太 8069, 嘉澤 3533, 萬海 2615.

**Vs today’s Taiwan files (Yahoo ranks already used):**
- Rank-page overlap is high: of 100 change-up rows, 22 with EOD turnover ≥ US$27m were already in the digest; 4 were not (7769, 6488.TPEX, 1519, 2618). Yahoo midday already had all four, but they were under the digest’s US$100m TECH_WATCH / NT$900m LU cuts (midday US$78m / 69m / 25m / 74m). So ranks did not uniquely discover names Yahoo missed; EOD turnover later cleared the cut for 7769 / 6488 / 2618.
- Buzz vs tape (midday Yahoo `cands.json`, FX 32.964764):
  - **6190 萬泰科** +8.82%, US$42.9m, RelVol **3.45×** — clears the NT$100m midday floor and the unusual-volume trigger. Would be **Tier B** (elevated RVol, no MOPS). Not in the digest (midday listed no Tier B; TECH_WATCH was capped at US$100m). Yahoo already had the row; buzz is what would have drawn attention to it.
  - **2355 敬鵬**, **8299 群聯**, **3701 大眾控** already in the LU lists.
  - **2305 全友** +9.98% LU, US$2.4m — below the NT$100m midday floor. “Resumes normal trading tomorrow” is unique colour for overnight_carry / thin C, not Soft-A/A today.
  - **2030 彰源** LU US$1.5m, **5230 雷笛克** LU US$2.7m — below floor.
  - **2603 長榮** +0.6% midday — not a mover.
  - **9933 中鼎**, **2615 萬海** — not in midday Yahoo cands.
  - MSCI adds **3189 / 8046 / 6274** were already TECH_WATCH. Buzz would improve the why-line, not the tier (no same-session MOPS; Soft-A still needs a concrete filing/deal).

**Verdict: keep with conditions.** Rank pages work over HTTP and should not be skipped as a “JS shell.” Buzz needs the browser; it is unique as attention/narrative (MSCI, 2305 resume, 6190) but buzz alone must not promote a name.

---

## 3. MOPS same-day filings

**HTTP:**
- `openapi.twse.com.tw/v1/opendata/t187ap04_L` — HTTP 200, 9,290 B, **5 rows, all 115/11/29 (weekend)**. Last-Modified **Sun 29 Nov 2026 21:24:32 GMT**. Still no 30 Nov rows at 13:12 CET / 20:12 Taipei (hours after the 13:30 close). Same 5 weekend items as the open/midday files (6706, 2884, 2376, 2727).
- `mopsov.twse.com.tw/mops/web/t05st02` — GET HTTP 200 after 12.6s (19,916 B form). ajax POST `ajax_t05st02` returned **「資料庫中查無需求資料」** or timed out (60s). New `mops.twse.com.tw/mops/web/t05st02` redirects to an error/home stub. `t05sr01_1` HTTP 000/timeout. ezsearch GET 200 (52,073 B form only).

**Browser:** `t05sr01_1` for 30 Nov loaded. Filings named: **6274 台燿** subsidiary land acquisition (19:31), **2344 華邦電** Kaohsiung fab phase 2 (18:47), 1623 buyback, **8087 halt from 12/1**, 2474 buyback >NT$300m (already known from prior days), 2609 container-ship plan, 2317 land rights, 7865 share swap, **4174/7876 resuming 12/1**. Mostly after the cash close.

**Would any have made Soft-A/A in today’s tape-only brief?** No, not the named ones: 19:31 / 18:47 are after 13:30, so they could not have changed the 09:50 open or 11:55 midday tiers. They are **overnight_carry for 1 Dec** (6274 was already midday TECH_WATCH +6.7% US$421m; 2344 was in the cut-by-cap list +7.2% US$180m). t187 alone missed all of today’s filings even after the close.

**Verdict: keep.** t187 is not a same-day source (stale through 11/29 here). Live t05sr01_1 / t05st02 are required; HTTP ajax is unreliable, so the browser pass is the one that actually gets 30 Nov rows.

---

## 4. Yahoo Japan rankings

**HTTP:** All 6 ranking URLs HTTP 403, 10,051 B, title 「欧州経済領域（EEA）およびイギリスからご利用のお客様へ」. No mover table.
**Browser:** not in this HTTP pass (Yahoo JP was not on the desktop browser list for this recheck).
**Vs Kabutan (today’s Tokyo files):** no Yahoo JP list to compare, so no unique name can be shown. Kabutan 2_1/2_9 (and TDnet) already supplied today’s TECH_WATCH set (285A, 6857, 6920, 5803, 5801, 6976, 4062, 5344, 278A).

**Verdict: keep with conditions.** Keep as primary only when egress is not geo-blocked; from this box it is 403. Kabutan was sufficient for discovery today. Do not skip Kabutan because Yahoo JP failed.

---

## 5. Stockhead (ASX)

**HTTP:** RSS **HTTP 200**, 1,353,098 B, 50 items (18 dated 30 Nov 2026). Home HTTP 200 (238,075 B); `/news/` redirected to `/just-in/` HTTP 200 (151,466 B). This is the opposite of last week’s frequent RSS 403 — RSS worked this afternoon.
**Browser:** Closing Bell loaded (ASX200 +1.08% 8,929.0). Leaders table: AEV +20, AHF +23, ARL +21, BPH +50, BST +52, CUL +20, DTM +20, EG1 +35, ENR +20, EVG +20, EXT +25, GRE +26, HWK +33, INF +20, INV +18. Stories: Ora Banda 1Moz Little Gem; Antipa Minyari PFS NPV $1.61bn; WCN Danvers maiden 20.4Mt Cu; Caravel 27-yr plan; Resolution tungsten; Evion record graphite.

**Vs today’s ASX files + MarkitDigital PS (200 items fetched 13:20 CET):**
The Stockhead catalysts were already in the official PS list overnight (29 Nov 21:17–21:35 UTC = 08:17–08:35 AEDT 30 Nov, before the open run): OBM Little Gem, WCN Danvers, AZY Minyari PFS, CVV DFS, RML tungsten, EVG India JV, TM1 PGM concentrates. So Stockhead did **not** uniquely invent these stories.

What the SIP files missed, despite that PS feed (Yahoo full-day bars):
- **OBM** +4.48%, **A$21.0m**, RVol 1.44× — clears open and midday floors; maiden 1Moz resource is a Soft-A-quality progress catalyst (RVol soft). Not in today’s files.
- **WCN** +4.55%, **A$623k**, RVol 2.98× — clears midday A$400k and the A$0.05 price floor; maiden resource. Not in today’s files.
- **AZY** +1.12%, A$401k — only just the midday floor, tape barely reacted; borderline file-only.
- **CVV** +15.63%, A$179k — clears the open A$150k floor, fails midday A$400k.
- **RML** +4.35%, A$913k — fails the A$0.05 price floor (A$0.024).
- Closing Bell leaders: almost all fail A$0.05 and/or A$400k (e.g. EVG +20% A$45k at A$0.012; BPH A$162; AHF A$51k). **BST +52% A$783k** was already in the midday file as B.

**Verdict: keep with conditions.** Try RSS first (it worked today). Useful as narrative backup that can flag PS the run failed to tier (OBM, WCN). Not a unique primary versus MarkitDigital. Skip only after RSS and the browser retry both fail.

---

## 6. lse.co.uk risers / fallers / ticker news

**HTTP:** 403 on risers, fallers and hot-topics (~5.7 KB Cloudflare), as expected.
**Browser:** `risers-and-fallers.html` 404; `risers.html` / `fallers.html` work. Top 10 risers: AMP +36%, GVMH +33%, BOR +27%, PNPL +23%, XSG +21%, ECO +19%, BCE +18%, NEWS +17%. Fallers: VTY −69%, DBV −22.5%, FUM −22%, 0RQP −15%, 0H22 −14%, HSM −14%, API −12.5%, CDL −11%, CRST −11%, PRO −10%.

**Vs today’s Europe files (Yahoo EOD/session bars, GBP turnover ÷ 0.83504 ≈ EUR):**
- Already in the files (A / near-miss / below price floor): VTY, DBV, CRST, BOR, ECO, XSG, NEWS, AMP (near-miss +22%, <€0.06M at the open), HSM (near-miss, ~€0).
- 0RQP / 0H22 are 0xxx cross-listings — correctly dropped.
- Not in the files, but all fail the €200k/€500k turnover floor (Yahoo): GVMH ≈ €1k, PNPL ≈ €15k, BCE ≈ €9k, FUM ≈ €9k, API ≈ €0.6k, CDL ≈ €1.6k, PRO ≈ €3.9k. AMP ≈ €112k still below floors. BOR ≈ €802k and ECO ≈ €816k now clear midday turnover but remain under the **£0.50 price floor** (≈10p / 42p), same reason they were excluded at the open.

Midday’s skip of LSE pages did not hide a new floor-cleared name in this top 10. Ticker-news SECTOR_WIRE was not re-checked in this HTTP pass (still 403); the open run already used the browser for that.

**Verdict: keep with conditions.** HTTP will be 403; the browser is required. Unique value is the LSE seed + SECTOR_WIRE on names with no Investegate RNS, not the raw top-10 % list. Today the browser top 10 added no new floor-cleared mover.

---

## 7. EQS ad-hoc (eqs-news.com)

**HTTP:** Homepage **HTTP 200**, 310,928 B, title “EQS News – Financial News & Events Directly From The Source”. No WordPress “critical error” (that was this morning’s 500). `/news/` and `/news/ad-hoc/` still **404**. The homepage general feed’s first 30 items include **zero `/news/ad-hoc/` links** (directors-dealings, voting-rights, buybacks, UK regulatory, corporate). The AD-HOC tab is still a client-side filter (URL does not change).
**FN RSS:** HTTP 200, 20 items, 30 Nov 06:21–09:45Z: InTiCa insolvency, EPH no capital increase, EvoNext price-range update, Accelleron/DESMI — all already in the Europe midday/open files. Older Fri/Thu ad-hocs (Softing, Deutsche Börse, etc.) were already in the open file. ARIVA HTTP 200 (278,373 B) matches the same 30 Nov names.

**Unique 30 Nov ad-hocs vs FN/ARIVA:** none visible on the HTTP general feed. Being down at the open did not hide a unique 30 Nov ad-hoc that FN/ARIVA missed.

**Verdict: keep with conditions.** The general feed is usable again over HTTP; the AD-HOC-only list still needs the browser. Keep FN/ARIVA as the German ad-hoc backbone. EQS is a cross-check, not the only path.

---

## 8. Market Index unusual-volume and gap pages (ASX)

**HTTP:** All seven `/scans/` URLs (unusual-volume, gap-up, gap-down, highest-turnover, top-gainers, top-losers, trading-halts) HTTP **403** Cloudflare “Just a moment…” (~5.7 KB). Pages that previously had tables in the HTML (top-gainers/losers/halts) are 403 from this box today too.
**Browser (today’s ASX runs, not this HTTP pass):** unusual-volume was the expected EOD snapshot for **27 Nov** (FFM, RWC, PNR, GTK, PAF, NHF, WEB) — already written into today’s files as prior-session context. Highest-turnover was live and was the primary mover source (CDA, etc.).

**Unique over HTTP:** nothing (403 + JS shells on UV/gap even when HTML loads). UV/gap are prior-close snapshots, so they are not live unique discovery versus highest-turnover + MarkitDigital + Yahoo. They remain useful only as yesterday-carry context.

**Verdict: keep with conditions.** Not worth a plain-HTTP attempt right now. Keep unusual-volume/gap as **browser-only prior-session context**. Do not treat them as a live unique source. Highest-turnover stays the live Market Index primary (browser).

---

## Cross-cutting

- Several “skips” were process skips (no browser in the slot), not proof the source is empty: CMoney ranks actually work over HTTP; Stockhead RSS worked today; MOPS t05st02 form loads but the ajax is flaky; t187 is stale for same-day.
- TPEx is the one source that failed on **both** HTTP and browser today.
- Biggest unique misses in today’s files were **not** from a missing source: OBM and WCN were already in the ASX PS feed; MOPS evening filings are carry for 1 Dec, not a same-session Soft-A miss.
