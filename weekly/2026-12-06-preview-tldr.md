# Weekly Recap & Preview — 2026-W49 TL;DR (week ended Fri 2026-12-04)

**Fire:** Sun 2026-12-06 17:47 ET · **Recap:** Nov 30 – Dec 4 (5 sessions) · **Forward:** Dec 7 – Dec 11
**Basis:** Fri Nov 27 close → Fri Dec 4 close. Read-only; no positions, no advice.

## The week in five bullets

- **Flat index, violent inside.** S&P 500 **7,297.07 (−0.01%)**, Nasdaq **+0.24%**, Russell 2000 **+0.82%**, Dow **−0.03%**. The S&P rose four straight sessions to 7,405.98, then lost **1.47% on Friday**. VIX compressed to 18.38 midweek and jumped **17.39%** on Friday.
- **The AI trade split in two.** Laggards: **QCOM −9.65%, ORCL −8.97%, MSFT −8.69%, NVDA −7.76%, ARM −5.92%**. Leaders: **CRWD +23.07%, MU +12.39%, PANW +27.85%, FTNT +27.69%, Anthropic (ANT) +37.1% Friday**. The trigger: the **NSA plus eight tech giants urged post-quantum encryption migration** on Wednesday. Crypto paid for it — **bitcoin ~−24% on the week**, below $50k Friday, ~$43k by Saturday.
- **Friday's AI selloff had a named cause.** The **WSJ reported OpenAI is behind its own Q4 revenue target** after a soft ChatGPT launch, and **Nvidia said it expects to delay its quarterly filing**. NVDA −7.81%, AMD/AVGO ~−8%, chip index −6.40%, COHR −9.5% (worst S&P name), FTNT +8.3% (best).
- **Payrolls went negative and the market liked it — but bonds disagreed.** November NFP **−6,000** (consensus +86–90K), unemployment **4.0%**, AHE **+0.2% to $38.10**, and Sept/Oct revised down a combined **78,000**. Yet ISM mfg **55.4**, ISM services **55.8**, Michigan **55.7** (10-month high) and claims **181,000** (57½-year low). The **10-year still rose 8.6bp to 5.022%**; gold **+3.95%**, silver **+6.85%**, DXY **+0.86%**, EUR/USD **1.0813** (20-month low), USD/JPY **160.94**.
- **Next week is the event week.** **FOMC Wed Dec 9 14:00 ET** — a 25bp hike to 4.00–4.25% is priced at **~95% post-payrolls** (87.5% pre-print, 98.9% on Nov 30); the live question is the 2027 dot plot, and the SEP publishes with the statement. **CPI Thu Dec 10 08:30 ET** lands the morning after — headline **3.7% y/y, −0.1% m/m; core 2.9% y/y, +0.2% m/m**. **Broadcom and Adobe both report Dec 9 AMC** (issuer-confirmed, calls 5:00 pm ET) with implied moves near ±10%; **Costco Dec 10 AMC**. Auctions: **3-year Mon ($58bn), 10-year Tue ($39bn), 30-year Thu ($22bn)**. The Fed blackout runs through Dec 10 — **three voices on Friday Dec 11**: Goolsbee 8:40 am CT, Waller 2:00 pm ET, Cook 2:15 pm ET.

## Universe: only one scheduled event

- **Costco (COST) Dec 10 AMC** is the *only* universe earnings date in Dec 7–11 (TradingView scanner, 24/24 names resolved; ORCL Dec 14 and MU Dec 17 are the next ones).
- **Ex-dividends in the window: GOOGL Dec 7 ($0.22) and WMT Dec 11 ($0.2475)** — both confirmed on the Nasdaq dividend API.
- **Read:** the two worst universe names this week (QCOM, ORCL, both ~−9%) have **no scheduled catalyst next week**, so forward-week risk is the factor, not the calendar.

## One-line source note

Every price, yield and weekly change came from the MCP bridge's `price_history` (100% served, no truncation) and was cross-checked against shibui (**0 mismatches > 0.05%** across 45 names) and the TradingView scanner (**0 mismatches > 0.02pp** on all 45 weekly percentages). **Six sources were degraded** — Yahoo's chart API (429), CBOE's index-history CSVs (403), no alternate index-history series reachable, the TradingView sector-index filter (zero rows), the primary BLS/ALM First pages (direct fetch blocked), and the absent `research/watchlist.yaml` (watchlist section omitted, universe published instead). Full detail and every conflict are in `weekly/2026-12-06-preview.md`.
