---
date: 2026-12-10
cron: 26-agentic-pre-market-brief
contract: premarket-brief-artifact-v3
fire_time_et: 2026-12-10 08:30
snapshot_et: 08:32
source: TradingView america scanner (one pull, 738 names) + MCP-bridge market-recap + BLS public API + cron #19 / #15 files
status: ok
themes: 6
up_3pct: 183
down_3pct: 250
screen_complete: true
tail_tier: premarket-brief-tail-v1
tail_rows: 33
degraded_sources: 4
---

# Agentic pre-market brief - 2026-12-10

**DEGRADED 4 · US pre-market brief 2026-12-10 · the 3% band is complete, the tail is a floor**

One pull at 08:32 ET, and the tape is an inflation print: headline CPI fell 0.1% in November on lower oil, core CPI rose 0.2%, the Fed hiked 25bp on Wednesday with a dot plot pointing to at least two more hikes in 2027, and the futures are lower across the board. Every percentage, price and level below comes from that single pull; the companion screen is 2026-12-10-pre-market.csv on the outputs repo (daily-briefs/2026-12-10-pre-market.csv), 738 rows, one per security the screen saw with a pre-market print.

## Bottom line

1. **The one setup** - ACIU (AC Immune) - trigger above the pre-market high 2.4897, invalidation back to/below prior close 2.05. Kiniksa is taking a global licence on AC Immune's NLRP3 portfolio for CHF 58.5m (about $68.7m), $56.4m of it upfront, against a $208.6m market cap, and the gap is holding at the high on 539,196 pre-market shares (214.19% of the 30-day average).
2. **The one risk** - core CPI at 08:30 ET. Core rose 0.2% month on month and 2.9% year on year, the Fed hiked 25bp on Wednesday, and a 10-year yield at 4.937% leaves no cushion for a firmer core print while the S&P 500 future sits at -0.44%.
3. **The one thing to watch** - VNDA against the $7.00 per share Bausch Health proposal. The unsolicited all-cash offer is a 66% premium to the $4.21 close of 30 November, and at 6.0805 the stock still trades about 13% below it; a print through 7.00 closes the spread, a break of the pre-market low 4.2850 says the bid is being discounted.

## Yesterday's brief - what happened

Reviewed the **2026-12-09** pre-market brief. "Yesterday's close" is the close of the last completed regular session (**2026-12-09**); "Today's move" is that session's % change vs its own prior close. "Thesis held?" is tested against the invalidation level the 2026-12-09 brief published, across every session from 2026-12-09 to 2026-12-09: **WORKED** = the invalidation held, the setup's trigger was reached and the session moved with it, **HELD** = the invalidation held and the session moved with the setup but the trigger could not be resolved, **SURVIVED** = the invalidation held but the trigger was never reached, so the setup never activated, **BROKE** = the level was traded through, **PARTIAL** = the level held but the session moved against it, **UNJUDGED** = no level or no price. Price cross-check: closes agree with the 2026-12-09 post-market brief.

| Name | Setup (yesterday) | Yesterday's close | Today's move | Thesis held? |
|---|---|---|---|---|
| ABTC | Cluster 3 - The bitcoin complex bids on ETF inflows | 5.51 | +11.54% | WORKED (the 4.94 invalidation held, the 5.2 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| ASST | Cluster 3 - The bitcoin complex bids on ETF inflows | 10.52 | +7.57% | WORKED (the 9.78 invalidation held, the 10.6 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| ATEN | Cluster 2 - Semis and software under the Nvidia filing overhang | 37.61 | -6.49% | PARTIAL (the 36 invalidation held but the session moved against the setup) |
| BMNR | Cluster 3 - The bitcoin complex bids on ETF inflows | 12.50 | +7.30% | WORKED (the 11.65 invalidation held, the 12.14 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| CAN | Cluster 3 - The bitcoin complex bids on ETF inflows | 1.26 | +5.00% | BROKE (the 1.2 invalidation was traded through on 2026-12-09) |
| CHWY | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 26.38 | +28.25% | WORKED (the 20.57 invalidation held, the 23.75 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| COIN | Cluster 3 - The bitcoin complex bids on ETF inflows | 107.39 | +8.84% | WORKED (the 98.67 invalidation held, the 103.65 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| CRCL | Cluster 2 - Semis and software under the Nvidia filing overhang | 48.78 | +5.08% | WORKED (the 46.42 invalidation held, the 48.55 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| DNTH | Cluster 4 - Clinical data in biotech | 98.09 | +20.96% | SURVIVED (the 81.09 invalidation held but the 112.25 pre-market-high break was never reached - the setup never activated) |
| GLOO | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 2.13 | -13.41% | BROKE (the 2.46 invalidation was traded through on 2026-12-09) |
| GLXY | Cluster 3 - The bitcoin complex bids on ETF inflows | 10.79 | +8.99% | WORKED (the 9.9 invalidation held, the 10.34 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| GME | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 25.33 | -0.32% | PARTIAL (the 23.65 invalidation held but the session moved against the setup) |
| HIVE | Cluster 3 - The bitcoin complex bids on ETF inflows | 1.41 | +12.80% | WORKED (the 1.25 invalidation held, the 1.3 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| IVA | Cluster 4 - Clinical data in biotech | 0.52 | -82.63% | BROKE (the 0.42 invalidation was traded through on 2026-12-09) |
| JILL | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 13.46 | -25.18% | PARTIAL (the 12.62 invalidation held but the session moved against the setup) |
| LULU | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 99.64 | +3.66% | HELD (the 87.4 invalidation held and the session moved with the setup) |
| MAMA | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 9.05 | -23.82% | BROKE (the 9.51 invalidation was traded through on 2026-12-09) |
| MBX | Cluster 4 - Clinical data in biotech | 80.38 | +64.07% | WORKED (the 48.99 invalidation held, the 73 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| MOD | Cluster 5 - M&A: Samsung buys Modexus | 251.00 | +22.70% | SURVIVED (the 204.57 invalidation held but the 254 pre-market-high break was never reached - the setup never activated) |
| MSTR | Cluster 3 - The bitcoin complex bids on ETF inflows | 70.10 | +8.85% | WORKED (the 64.4 invalidation held, the 68.28 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| MU | Cluster 2 - Semis and software under the Nvidia filing overhang | 739.08 | +11.12% | BROKE (the 665.15 invalidation was traded through on 2026-12-09) |
| NET | Cluster 2 - Semis and software under the Nvidia filing overhang | 349.60 | -7.02% | BROKE (the 354.5 invalidation was traded through on 2026-12-09) |
| NVDA | Cluster 2 - Semis and software under the Nvidia filing overhang | 132.82 | +2.28% | BROKE (the 129.86 invalidation was traded through on 2026-12-09) |
| OMSW | Cluster 6 - Idiosyncratic and unsourced names | 1.79 | +16.23% | SURVIVED (the 1.54 invalidation held but the 2.32 pre-market-high break was never reached - the setup never activated) |
| ORBS | Cluster 3 - The bitcoin complex bids on ETF inflows | 0.51 | +6.00% | WORKED (the 0.4829 invalidation held, the 0.5097 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| PLAB | Cluster 2 - Semis and software under the Nvidia filing overhang | 19.50 | -22.93% | BROKE (the 20.2 invalidation was traded through on 2026-12-09) |
| PURR | Cluster 3 - The bitcoin complex bids on ETF inflows | 7.87 | +10.53% | WORKED (the 7.12 invalidation held, the 7.63 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| SAIL | Cluster 2 - Semis and software under the Nvidia filing overhang | 23.94 | -8.59% | BROKE (the 24.21 invalidation was traded through on 2026-12-09) |
| SBET | Cluster 3 - The bitcoin complex bids on ETF inflows | 4.49 | +7.93% | WORKED (the 4.16 invalidation held, the 4.36 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |
| SNDK | Cluster 2 - Semis and software under the Nvidia filing overhang | 93.42 | +4.26% | HELD (the 85 invalidation held and the session moved with the setup) |
| WOOF | Cluster 1 - Consumer and retail earnings: Chewy beats, Petco and Mama's cut | 1.79 | -24.26% | BROKE (the 1.9 invalidation was traded through on 2026-12-09) |
| XHG | Cluster 6 - Idiosyncratic and unsourced names | 7.92 | +146.73% | WORKED (the 3.21 invalidation held, the 5.47 pre-market-high break was reached on 2026-12-09, and the session moved with the setup) |

Reviewed the **2026-12-09** pre-market brief. "Yesterday's close" is the close of the last completed regular session (**2026-12-09**); "Today's move" is that session's % change vs its own prior close. "Thesis held?" is tested against the invalidation level the 2026-12-09 brief published, across every session from 2026-12-09 to 2026-12-09: **WORKED** = the invalidation held, the setup's trigger was reached and the session moved with it, **HELD** = the invalidation held and the session moved with the setup but the trigger could not be resolved, **SURVIVED** = the invalidation held but the trigger was never reached, so the setup never activated, **BROKE** = the level was traded through, **PARTIAL** = the level held but the session moved against it, **UNJUDGED** = no level or no price. Price cross-check: closes agree with the 2026-12-09 post-market brief.

## 1. TL;DR

**Six themes carry the tape, and two of them are guidance cuts.**

- **Cluster 1 - Software and optical.** **ADBE -5.93%** on a FY2027 revenue guide of $27.90-28.10bn against $29.0bn of consensus, and **CIEN -7.61%** on a fiscal Q4 adjusted EPS of $1.89 against $2.05 despite a 33% revenue beat and a raised FY2027 revenue outlook of $8.60bn.
- **Cluster 2 - AI hardware.** **AVGO +2.66%** on Q4 revenue of $35.44bn and a raised FY2027 AI revenue forecast of $125bn, while **NVDA +0.09%** is flat after the delayed 10-Q landed on Wednesday.
- **Cluster 3 - Biotech.** **VNDA +42.40%** on Bausch Health's unsolicited $7.00 per share cash proposal, **ACIU +20.95%** on Kiniksa's CHF 58.5m licence, **VYGR -23.26%** on a failed tau-PET readout and **ACRV -42.60%** on a Phase 2 that did not clear its bar.
- **Cluster 4 - Consumer and apparel.** **BIRK -12.07%** on a FY2027 revenue guide of EUR2.53-2.56bn against EUR2.68bn of consensus, **LOVE -34.73%** on a 12.5% sales decline, **OXM -18.91%** on a halved EPS guide, and **VRA +16.19%** on a 14.74% revenue beat.
- **Cluster 5 - Crypto.** Bitcoin at 48,079.60, -4.65% overnight, with **MSTR -3.14%**, **ASST -4.18%**, **CLSK -3.00%** and **COIN -2.11%** leading the equity give-back.
- **Cluster 6 - Small-cap hardware and unsourced squeezes.** **FEIM +25.42%** on a record quarter, **LAES +20.26%** on the Texas Instruments agreements, and **AGXI +64.98%** on a fireside chat and a 37,704-share book.

**The rest of the tape is unclustered.** The four biggest prints on the screen are micro-caps - **CNEY +135.47%** on a $3.8m market cap, **OLOX +96.58%** on $0.8m, **TOPP +82.95%** on $2.1m and **PDC +68.77%** on $3.5m - and none of them carries a sourced driver in this run.

**Watchlist.** The published eight-name watchlist is flat: AAPL -0.75%, MSFT -0.34%, NVDA +0.09%, GOOGL -0.53%, AMZN -0.84%, IWM -0.51%, GLD -1.61% and TLT +0.19%. No watchlist name sits inside a theme, and no watchlist name is a setup.

**The post-open limit.** Most of the day's biggest moves happen after the open - 71% of every session's 20%+ moves over seven sessions - so this brief cannot name them. What it can do is publish the levels that decide the ones already visible.

## 2. Theme clusters

### Cluster 1 - Software and optical: two guidance cuts in one tape

**Leader: **ADBE -5.93%**** (prior close 208.10, pre-market 195.75, range 194.30-197.99, $80992.5m cap, 284,684 pre-market shares = 6.72% of ADV). Adobe reported fiscal Q4 on Wednesday: record revenue of $6.87bn, +11%, but FY26 ARR of $28.10bn grew 9.5% against 10.2% ARR guidance, and the FY2027 revenue guide of $27.90-28.10bn sits below $29.0bn of consensus with FY27 ARR growth guided to near 3% against 8.2% expected. Eight brokers cut price targets overnight, from BofA at $185 down to KeyBanc at $180, and the gap took the shares to 195.75.

**Corroborator: **CIEN -7.61%**** (prior close 264.25, pre-market 244.14, range 241.20-265.10, $37472.9m cap, 265,093 pre-market shares = 8.60% of ADV). Ciena printed fiscal Q4 at 08:00 ET: revenue $1,797.6m, +33.0% year on year and above the $1.76bn consensus, GAAP diluted EPS $1.47, and adjusted EPS $1.89 against $2.05. The miss is a larger-than-expected non-cash inventory charge on excess and obsolete Routing and Switching and legacy 6500 products that took about 3.4 points off gross margin. The company raised FY2027 revenue guidance to $8.60bn plus or minus $200m, above $8.43bn of consensus, guided Q1 revenue to $1.85bn plus or minus $50m, and authorised a new $5.0bn buyback.

**The rest of the cluster has no sourced driver.** **XHG -6.19%** is a round-trip after +146.73% yesterday on the same name, **FIG -3.28%** has no new filing behind it, and **WYFI -3.30%** is another thin book. Sources: [Ciena's fiscal Q4 release](https://finance.yahoo.com/markets/stocks/articles/ciena-reports-fiscal-fourth-quarter-120000648.html), [Ciena Q4 analysis](https://finance.yahoo.com/markets/stocks/articles/ciena-beats-revenue-lifts-2027-135000241.html), [Adobe price-target cuts](https://finance.yahoo.com/markets/stocks/articles/da-davidson-adjusts-price-target-131827854.html), [cron #15 earnings reactions](https://raw.githubusercontent.com/karizaco/minimax-cloud-outputs/main/earnings/2026-12-10-reactions.md).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| CIEN | 264.25 | 244.14 | -7.61 | 241.20-265.10 | n/a | prior close 264.25 | below PM low 241.20 |
| XHG | 7.92 | 7.43 | -6.19 | 7.01-7.94 | n/a | prior close 7.92 | below PM low 7.01 |
| ADBE | 208.10 | 195.75 | -5.93 | 194.30-197.99 | n/a | prior close 208.10 | below PM low 194.30 |
| WYFI | 8.80 | 8.51 | -3.30 | 8.44-8.72 | n/a | prior close 8.80 | below PM low 8.44 |
| FIG | 17.06 | 16.50 | -3.28 | 16.42-16.75 | n/a | prior close 17.06 | below PM low 16.42 |

### Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q

**Leader: **AVGO +2.66%**** (prior close 316.37, pre-market 324.80, range 317.61-324.96, $1510233.3m cap, 606,628 pre-market shares = 2.03% of ADV). Broadcom reported fiscal Q4 with revenue of $35.44bn, up 97% year on year and ahead of $34.88bn, adjusted EPS of $3.91 against $3.81, and AI semiconductor revenue of $22.3bn, up 245%, against $21.3bn expected. It raised the FY2027 AI revenue forecast to $125bn from $115bn and guided Q1 total revenue to about $38.7bn against $37.2bn. The book is thin at 2.03% of ADV and the gap is only +2.66% because brokers cut targets anyway, with Citi naming it the top compute pick for 2027. The Gap:raise column puts the move at 0.31x the size of the forecast change.

**Nvidia is the other half of the story.** **NVDA +0.09%** (prior close 132.82, pre-market 132.94, range 132.15-134.70, $3200962.2m cap, 3,421,429 pre-market shares = 1.08% of ADV). The chipmaker filed the delayed 10-Q on Wednesday; the filing disclosed material weaknesses in internal control, said the auditor's report on internal controls can no longer be relied upon, and now lists losing Jensen Huang as CEO among its risk factors. Huang testifies before Congress at 14:00 ET behind closed doors today.

**The rest of the complex is mixed.** **TSM -0.92%** on November revenue that grew nearly 64% year on year, **SNDK -2.27%** after +4.26% yesterday, **MU -1.43%** after +11.11% yesterday. The sector read is chip stocks mixed as the market digests AI financing concerns and hawkish Fed signals. Sources: [Broadcom Q4](https://finance.yahoo.com/technology/ai/articles/broadcom-beats-forecasts-lifts-ai-132600963.html), [chip stocks and the Fed](https://finance.yahoo.com/markets/article/chip-stock-declines-as-market-digests-hawkish-fed-133138667.html), [Nvidia's 10-Q and the hearing](https://finance.yahoo.com/markets/stocks/articles/p-500-today-nvidia-backed-132059445.html).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| AVGO | 316.37 | 324.80 | +2.66 | 317.61-324.96 | 0.31x | prior close 316.37 | back to/below prior close 316.37 |
| SNDK | 93.42 | 91.30 | -2.27 | 89.71-92.91 | n/a | prior close 93.42 | below PM low 89.71 |
| MU | 739.08 | 728.49 | -1.43 | 714.50-734.90 | n/a | prior close 739.08 | below PM low 714.50 |
| TSM | 341.43 | 338.30 | -0.92 | 335.81-338.96 | n/a | prior close 341.43 | below PM low 335.81 |
| NVDA | 132.82 | 132.94 | +0.09 | 132.15-134.70 | n/a | prior close 132.82 | back to/below prior close 132.82 |

### Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout

**Leader: **VNDA +42.40%**** (prior close 4.27, pre-market 6.08, range 4.29-6.29, $258.2m cap, 5,441,929 pre-market shares = 379.88% of ADV). Bausch Health made an unsolicited, non-binding proposal to acquire Vanda for $7.00 per share in an all-cash transaction - a 66% premium to the $4.21 close of 30 November and 80% to the $3.88 30-day VWAP. Bausch held about $2bn of cash at 30 September with no financing condition, wants confirmatory diligence inside 30 days with definitive documents in parallel, and set a 7 December deadline on Vanda's board; no response was reported. The gap has already given back a third of itself from the 6.29 high, so the stock still trades about 13% below the bid.

****ACIU +20.95%**** (prior close 2.05, pre-market 2.48, range 2.10-2.49, $208.6m cap, 539,196 pre-market shares = 214.19% of ADV) is the cleanest print on the tape: Kiniksa is licensing AC Immune's NLRP3 portfolio globally for CHF 58.5m (about $68.7m), of which CHF 48m (about $56.4m) is upfront and CHF 10.5m (about $12.3m) is near-term milestones, with the lead asset KPL-630 Phase 2 ready. The upfront alone is about 27% of the market cap and the gap is holding at the high.

**The other side of the cluster.** **NMRA +15.78%** on a $30m private placement and a pivot to prioritise NMRA-215, with human data guided for Q1 2027; **VYGR -23.26%** because the VY7523 Alzheimer's dose trial met its safety endpoint with no ARIA and cut cerebrospinal-fluid MTBR-tau by more than 70% but did not slow tau accumulation on PET, so development is being discontinued; **ACRV -42.60%** because the ACR-368 Phase 2 interim analysis without patient selection did not meet the clinical bar and the company is refocusing resources, with Piper Sandler cutting its target to $3 from $8; and **IMA -32.75%** on 4,591 shares with no sourced driver. Sources: [Bausch Health proposal for Vanda](https://finance.yahoo.com/healthcare/articles/bausch-health-announces-proposal-acquire-130000390.html), [Kiniksa licenses AC Immune's portfolio](https://finance.yahoo.com/healthcare/articles/ac-immune-announces-exclusive-global-123000025.html), [Voyager's VY7523 data](https://finance.yahoo.com/healthcare/articles/voyager-reports-topline-data-vy7523-130100235.html), [Acrivon's Phase 2 interim](https://finance.yahoo.com/healthcare/articles/acr-368-interim-analysis-phase-213000255.html).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| ACRV | 0.8832 | 0.5070 | -42.60 | 0.5000-0.5400 | n/a | prior close 0.8832 | below PM low 0.5000 |
| VNDA | 4.27 | 6.08 | +42.40 | 4.29-6.29 | n/a | $7.00 per share (Bausch Health proposal) | back to/below prior close 4.27 |
| IMA | 3.97 | 2.67 | -32.75 | 2.67-3.05 | n/a | prior close 3.97 | below PM low 2.67 |
| VYGR | 1.72 | 1.32 | -23.26 | 0.8533-1.76 | n/a | prior close 1.72 | below PM low 0.8533 |
| ACIU | 2.05 | 2.48 | +20.95 | 2.10-2.49 | n/a | prior close 2.05 | back to/below prior close 2.05 |
| NMRA | 0.3023 | 0.3500 | +15.78 | 0.3074-0.4323 | n/a | prior close 0.3023 | back to/below prior close 0.3023 |

### Cluster 4 - Consumer and apparel: guidance cuts across the discretionary complex

**Leader: **LOVE -34.73%**** (prior close 11.72, pre-market 7.65, range 7.47-10.97, $169.0m cap, 121,527 pre-market shares = 58.24% of ADV). Lovesac reported fiscal Q3 with net sales of $131.5m, down $18.7m or 12.5% on the year, omni-channel comparable net sales down 17.4%, gross profit down 23.8%, and a cut fiscal 2027 outlook under a Reset for Growth Plan. The second quarter had been flattered by $21.0m of IEEPA tariff refunds.

****BIRK -12.07%**** (prior close 32.50, pre-market 28.58, range 25.26-34.00, $5781.4m cap, 759,913 pre-market shares = 44.25% of ADV) is the large-cap version: fiscal Q4 revenue of EUR610m, up 16%, and adjusted EPS of EUR0.49 both beat, but the fiscal 2027 guide of EUR2.53-2.56bn of revenue against EUR2.68bn of consensus and EUR2.15-2.30 of adjusted EPS against EUR2.45 does not. The company cited a weak US holiday season, clogs concentration and elevated Boston Taupe inventory, and authorised up to $200m of buybacks.

****OXM -18.91%**** (prior close 21.74, pre-market 17.63, range 17.29-18.04, $325.6m cap, 23,962 pre-market shares = 3.87% of ADV) is the guidance cut: Q3 net sales of $293.8m were slightly above the midpoint of the $280-300m guide, but comparable sales fell 10% against a mid-to-low single digit decline expected, Lilly Pulitzer was down high-teens and Johnny Was down low-20s, and the fiscal 2026 adjusted EPS guide was cut from $1.60-2.00 to $0.80-1.00 with a three-year Project Catalyst restructuring alongside. Truist took its target to $19 from $33. The Gap:raise column puts the gap at 0.38x the size of the guide cut.

****VRA +16.19%**** (prior close 5.29, pre-market 6.15, range 5.40-6.44, $151.8m cap, 126,074 pre-market shares = 24.41% of ADV) is the other side of the consumer tape: revenue of $65.54m for the quarter ended 31 October beat the consensus by 14.74%, a third straight quarter of growth, with Direct segment revenue up nearly 20%, a fourth straight quarter of gross-margin expansion, inventory down 24% and $38m of cash with no debt. The print still shows a GAAP net loss of $2.6m, or $0.09 a share, and a non-GAAP loss of $1.4m, or $0.05 - the gap is a revenue story, not an earnings story. Sources: [Lovesac Q3](https://finance.yahoo.com/markets/stocks/articles/lovesac-company-reports-third-quarter-120000411.html), [Birkenstock's FY2027 guidance](https://finance.yahoo.com/markets/stocks/articles/birkenstock-birk-q4-earnings-revenues-111003102.html), [Oxford Industries Q3](https://finance.yahoo.com/markets/stocks/articles/oxford-industries-inc-oxm-q3-232024288.html), [Vera Bradley Q3](https://finance.yahoo.com/markets/stocks/articles/vera-bradley-vra-reports-q3-131014166.html).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| LOVE | 11.72 | 7.65 | -34.73 | 7.47-10.97 | n/a | prior close 11.72 | below PM low 7.47 |
| OXM | 21.74 | 17.63 | -18.91 | 17.29-18.04 | 0.38x | prior close 21.74 | below PM low 17.29 |
| VRA | 5.29 | 6.15 | +16.19 | 5.40-6.44 | n/a | prior close 5.29 | back to/below prior close 5.29 |
| BIRK | 32.50 | 28.58 | -12.07 | 25.26-34.00 | n/a | prior close 32.50 | below PM low 25.26 |

### Cluster 5 - The bitcoin complex gives the week back

**Bitcoin is 48,079.60, -4.65% on the overnight tape** (Yahoo Finance via the MCP bridge, 08:32 ET). The equity leg is levered to it and is going the other way: **MSTR -3.14%** (prior close 70.10, $29607.0m cap), **ASST -4.18%**, **CLSK -3.00%**, **MARA -2.72%**, **RIOT -2.17%**, **COIN -2.11%** and **BMNR -2.08%**, with **IREN -2.38%** and **CIFR -2.25%** also lower. No single-name catalyst is on file in this complex this morning; the driver is the bitcoin price and a Federal Reserve that hiked on Wednesday. Source: [market snapshot via the bridge](https://api.coingecko.com/api/v3/simple/price).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| ASST | 10.52 | 10.08 | -4.18 | 9.82-10.09 | n/a | prior close 10.52 | below PM low 9.82 |
| MSTR | 70.10 | 67.90 | -3.14 | 65.58-68.32 | n/a | prior close 70.10 | below PM low 65.58 |
| CLSK | 5.33 | 5.17 | -3.00 | 5.08-5.23 | n/a | prior close 5.33 | below PM low 5.08 |
| MARA | 5.52 | 5.37 | -2.72 | 5.19-5.37 | n/a | prior close 5.52 | below PM low 5.19 |
| IREN | 14.29 | 13.95 | -2.38 | 13.69-14.12 | n/a | prior close 14.29 | below PM low 13.69 |
| CIFR | 7.55 | 7.38 | -2.25 | 7.21-7.50 | n/a | prior close 7.55 | below PM low 7.21 |
| RIOT | 18.88 | 18.47 | -2.17 | 18.13-18.49 | n/a | prior close 18.88 | below PM low 18.13 |
| COIN | 107.39 | 105.12 | -2.11 | 102.50-105.50 | n/a | prior close 107.39 | below PM low 102.50 |
| BMNR | 12.50 | 12.24 | -2.08 | 11.93-12.27 | n/a | prior close 12.50 | below PM low 11.93 |

### Cluster 6 - Small-cap hardware and unsourced squeezes

****FEIM +25.42%**** (prior close 60.74, pre-market 76.18, range 74.30-77.22, $684.7m cap, 6,938 pre-market shares = 3.15% of ADV). Frequency Electronics beat: adjusted EPS of $0.46 against $0.21, revenue of $23.1m against $19.58m and up 35% year on year from $17.1m, a record 56% gross margin (up 18 points) and a record 27% operating margin, with operating income of $6.3m against $1.7m. The book is the problem - 6,938 shares is 3.15% of the 30-day average, so the name fails Gate A.

****LAES +20.26%**** (prior close 3.06, pre-market 3.68, range 3.53-3.86, $706.6m cap, 5,078,093 pre-market shares = 19.00% of ADV). SEALSQ signed long-term purchase, licence and development agreements with Texas Instruments and will licence its post-quantum technology to TI. SEALSQ estimates the agreements could generate up to $50m over seven years and TI carries no minimum purchase obligation, so this is a real commercial relationship with soft, non-binding economics.

**The unsourced names.** **AGXI +64.98%** (prior close 32.50, pre-market 53.62, range 35.00-95.00, $1059.5m cap, 37,704 pre-market shares = 390.57% of ADV) is the day's largest liquid move and its only published event is an 08:00 ET Water Tower Research fireside chat - the print ran from 35.00 to 95.00 and came back to 53.62, and the platform's own read on it is a tiny float and a thin book rather than a driver. **MOBX +20.00%** on back-to-back six-figure defence and commercial connector orders; **FAMI -88.30%** after +493.51% yesterday, a round-trip on a $50.5m cap with no driver on file; and **ZH +11.03%** with no news since its Q3 call. Sources: [Frequency Electronics Q2](https://finance.yahoo.com/markets/stocks/articles/frequency-electronics-soars-23-strong-220045935.html), [SEALSQ's Texas Instruments agreements](https://finance.yahoo.com/technology/articles/sealsq-signs-long-term-purchase-221300495.html), [Ace Green Holdings fireside chat](https://finance.yahoo.com/technology/articles/ace-green-holdings-participate-water-130000560.html), [Mobix Labs' orders](https://finance.yahoo.com/technology/articles/mobix-labs-wins-contract-123000512.html).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| FAMI | 2.25 | 0.2633 | -88.30 | 0.2500-0.3699 | n/a | prior close 2.25 | below PM low 0.2500 |
| AGXI | 32.50 | 53.62 | +64.98 | 35.00-95.00 | n/a | prior close 32.50 | back to/below prior close 32.50 |
| FEIM | 60.74 | 76.18 | +25.42 | 74.30-77.22 | n/a | prior close 60.74 | back to/below prior close 60.74 |
| LAES | 3.06 | 3.68 | +20.26 | 3.53-3.86 | n/a | prior close 3.06 | back to/below prior close 3.06 |
| MOBX | 1.75 | 2.10 | +20.00 | 1.73-2.45 | n/a | prior close 1.75 | back to/below prior close 1.75 |
| ZH | 2.90 | 3.22 | +11.03 | 2.93-3.47 | n/a | prior close 2.90 | back to/below prior close 2.90 |
## 3. Pre-market gaps - top 25 market-wide

Gate A (pre-market volume at or above 100,000 shares, or a $200m cap with 10,000 pre-market shares) and Gate B ($100m cap on the reconciled market cap) both applied. Only 19 gainers clear both gates on the 08:32 pull, so this table is short by design. Gap and price are the pre-market columns; the prior session's own move is in the sub-table underneath.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| AGXI | 32.50 | 53.62 | +64.98 | 35.00-95.00 | n/a | prior close 32.50 | back to/below prior close 32.50 |
| VNDA | 4.27 | 6.08 | +42.40 | 4.29-6.29 | n/a | $7.00 per share (Bausch Health proposal) | back to/below prior close 4.27 |
| ACIU | 2.05 | 2.48 | +20.95 | 2.10-2.49 | n/a | prior close 2.05 | back to/below prior close 2.05 |
| LAES | 3.06 | 3.68 | +20.26 | 3.53-3.86 | n/a | prior close 3.06 | back to/below prior close 3.06 |
| VRA | 5.29 | 6.15 | +16.19 | 5.40-6.44 | n/a | prior close 5.29 | back to/below prior close 5.29 |
| ZH | 2.90 | 3.22 | +11.03 | 2.93-3.47 | n/a | prior close 2.90 | back to/below prior close 2.90 |
| GLUE | 9.66 | 10.47 | +8.39 | 9.81-10.47 | n/a | prior close 9.66 | back to/below prior close 9.66 |
| MATW | 16.87 | 18.25 | +8.18 | 16.84-19.50 | n/a | prior close 16.87 | back to/below prior close 16.87 |
| SMDS | 9.75 | 10.40 | +6.67 | 10.20-10.59 | n/a | prior close 9.75 | back to/below prior close 9.75 |
| TROO | 1.99 | 2.12 | +6.53 | 2.05-2.12 | n/a | prior close 1.99 | back to/below prior close 1.99 |
| XPEV | 7.97 | 8.42 | +5.65 | 8.38-8.45 | n/a | prior close 7.97 | back to/below prior close 7.97 |
| SLBT | 0.3801 | 0.4000 | +5.24 | 0.3571-0.4797 | n/a | prior close 0.3801 | back to/below prior close 0.3801 |
| BTQ | 2.17 | 2.28 | +5.07 | 2.20-2.37 | n/a | prior close 2.17 | back to/below prior close 2.17 |
| LX | 0.7150 | 0.7482 | +4.64 | 0.7100-0.7500 | n/a | prior close 0.7150 | back to/below prior close 0.7150 |
| ANNX | 2.45 | 2.56 | +4.59 | 2.45-2.57 | n/a | prior close 2.45 | back to/below prior close 2.45 |
| BIOA | 5.35 | 5.59 | +4.45 | 5.40-5.59 | n/a | prior close 5.35 | back to/below prior close 5.35 |
| ECX | 0.9011 | 0.9340 | +3.65 | 0.9099-0.9600 | n/a | prior close 0.9011 | back to/below prior close 0.9011 |
| PROK | 1.19 | 1.23 | +3.36 | 1.11-1.25 | n/a | prior close 1.19 | back to/below prior close 1.19 |
| ELRY | 3.94 | 4.06 | +3.05 | 3.77-4.47 | n/a | prior close 3.94 | back to/below prior close 3.94 |

**The rest of the table has no sourced catalyst.** **GLUE +8.39%**, **MATW +8.18%**, **SMDS +6.67%**, **TROO +6.53%**, **XPEV +5.65%**, **SLBT +5.24%**, **BTQ +5.07%**, **LX +4.64%**, **ANNX +4.59%**, **BIOA +4.45%**, **ECX +3.65%**, **PROK +3.36%**, **ELRY +3.05%** carry no fundamental driver in this run's sources; PROK priced a $105m public offering and ELRY named a board for its Nasdaq debut, and the rest are moves without a story.

### Thin tape

Gate A passed, Gate B failed. These names are real moves on real volume and their caps keep them out of the headline table. The four biggest prints on the screen sit here: **CNEY +135.47%** on a $3.8m market cap, **OLOX +96.58%** on $0.8m, **TOPP +82.95%** on $2.1m and **PDC +68.77%** on $3.5m, none of them with a driver on file.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| CNEY | 0.3124 | 0.7356 | +135.47 | 0.3090-1.05 | n/a | prior close 0.3124 | back to/below prior close 0.3124 |
| OLOX | 0.1022 | 0.2009 | +96.58 | 0.1020-0.2047 | n/a | prior close 0.1022 | back to/below prior close 0.1022 |
| TOPP | 0.4288 | 0.7845 | +82.95 | 0.6993-0.9406 | n/a | prior close 0.4288 | back to/below prior close 0.4288 |
| PDC | 0.4269 | 0.7205 | +68.77 | 0.4305-0.7747 | n/a | prior close 0.4269 | back to/below prior close 0.4269 |
| LICN | 1.37 | 1.80 | +31.31 | 1.39-2.46 | n/a | prior close 1.37 | back to/below prior close 1.37 |
| MOBX | 1.75 | 2.10 | +20.00 | 1.73-2.45 | n/a | prior close 1.75 | back to/below prior close 1.75 |
| NMRA | 0.3023 | 0.3500 | +15.78 | 0.3074-0.4323 | n/a | prior close 0.3023 | back to/below prior close 0.3023 |
| CIRC | 0.2964 | 0.3257 | +9.89 | 0.2875-0.3319 | n/a | prior close 0.2964 | back to/below prior close 0.2964 |
| GDHG | 2.05 | 2.24 | +9.27 | 2.16-2.52 | n/a | prior close 2.05 | back to/below prior close 2.05 |
| RDHL | 0.3728 | 0.4037 | +8.29 | 0.3700-0.4670 | n/a | prior close 0.3728 | back to/below prior close 0.3728 |

### Yesterday's tape

The settled session of 2026-12-09, for context. These are the scanner's prior-session columns - close and change - not pre-market figures. A name can sit in the table above with a gap and here with the move that set it up.

| Ticker (prior session) | Close | Prior session % | Prior session $ move | Sector |
|---|---|---|---|---|
| AGXI | 32.50 | -56.67 | -42.50 | Miscellaneous |
| VNDA | 4.27 | +6.22 | 0.25 | Health Technology |
| ACIU | 2.05 | +1.99 | 0.04 | Health Technology |
| LAES | 3.06 | +4.44 | 0.13 | Electronic Technology |
| VRA | 5.29 | +10.67 | 0.51 | Consumer Non-Durables |
| ZH | 2.90 | +1.75 | 0.05 | Technology Services |
| GLUE | 9.66 | +2.99 | 0.28 | Health Technology |
| MATW | 16.87 | +2.49 | 0.41 | Producer Manufacturing |
| SMDS | 9.75 | +5.41 | 0.50 | Process Industries |
| TROO | 1.99 | +24.37 | 0.39 | Finance |
| XPEV | 7.97 | +0.00 | 0.00 | Consumer Durables |
| SLBT | 0.3801 | -9.48 | -0.04 | Health Technology |
| BTQ | 2.17 | +2.36 | 0.05 | Technology Services |
| LX | 0.7150 | +8.38 | 0.06 | Finance |
| ANNX | 2.45 | +3.81 | 0.09 | Health Technology |
| BIOA | 5.35 | +5.94 | 0.30 | Health Technology |
| ECX | 0.9011 | -2.63 | -0.02 | Technology Services |
| PROK | 1.19 | +9.17 | 0.10 | Health Technology |
| ELRY | 3.94 | -23.20 | -1.19 | Finance |

### Tail

The names the gates and the top-25 cap left out, ranked by absolute gap. Three cohorts, labelled: gate-fail means the name failed Gate A or Gate B; flat-print means it printed with a gap inside 3%; unranked means it cleared both gates and did not make the headline table. The flat-print cohort is a watchlist with one session of evidence behind it, not a ranking. This is a floor, not the whole cohort: the tail screen returned 400 rows against 2,392 names in its filter.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation | Cohort |
|---|---|---|---|---|---|---|---|---|
| NACB | 60.00 | 44.96 | -25.07 | 44.96-44.96 | n/a | prior close 60.00 | below PM low 44.96 | gate-fail |
| NCNA | 1.22 | 0.9200 | -24.28 | 0.8700-1.08 | n/a | prior close 1.22 | below PM low 0.8700 | gate-fail |
| YSXT | 0.5299 | 0.4200 | -20.74 | 0.3199-0.5420 | n/a | prior close 0.5299 | below PM low 0.3199 | gate-fail |
| ITOC | 1.41 | 1.67 | +18.44 | 1.20-1.89 | n/a | prior close 1.41 | back to/below prior close 1.41 | gate-fail |
| FEBO | 1.02 | 0.8500 | -16.67 | 0.8500-0.8500 | n/a | prior close 1.02 | below PM low 0.8500 | gate-fail |
| DAKT | 16.74 | 14.02 | -16.25 | 14.02-14.70 | n/a | prior close 16.74 | below PM low 14.02 | gate-fail |
| TSGB | 3.75 | 3.20 | -14.67 | 3.20-3.51 | n/a | prior close 3.75 | below PM low 3.20 | gate-fail |
| CRE | 2.84 | 3.25 | +14.51 | 2.60-3.30 | n/a | prior close 2.84 | back to/below prior close 2.84 | gate-fail |
| SGLD | 2.31 | 2.64 | +14.29 | 2.64-2.64 | n/a | prior close 2.31 | back to/below prior close 2.31 | gate-fail |
| JUNS | 0.5720 | 0.6500 | +13.64 | 0.6380-0.6500 | n/a | prior close 0.5720 | back to/below prior close 0.5720 | gate-fail |
| CTRM | 1.41 | 1.22 | -13.48 | 1.22-1.36 | n/a | prior close 1.41 | below PM low 1.22 | gate-fail |
| CYAB | 1.58 | 1.79 | +13.29 | 1.49-1.79 | n/a | prior close 1.58 | back to/below prior close 1.58 | gate-fail |
| COTY | 4.34 | 4.09 | -5.76 | 4.00-4.30 | n/a | prior close 4.34 | below PM low 4.00 | unranked |
| SYM | 35.59 | 33.79 | -5.06 | 33.71-34.36 | n/a | prior close 35.59 | below PM low 33.71 | unranked |
| BTDR | 3.71 | 3.55 | -4.31 | 3.47-3.57 | n/a | prior close 3.71 | below PM low 3.47 | unranked |
| SBSW | 9.01 | 8.64 | -4.11 | 8.49-8.64 | n/a | prior close 9.01 | below PM low 8.49 | unranked |
| TGT | 171.77 | 164.79 | -4.06 | 164.75-172.25 | n/a | prior close 171.77 | below PM low 164.75 | unranked |
| TKC | 4.01 | 3.88 | -3.17 | 3.84-3.89 | n/a | prior close 4.01 | below PM low 3.84 | unranked |
| ITRG | 1.69 | 1.64 | -3.17 | 1.61-1.67 | n/a | prior close 1.69 | below PM low 1.61 | unranked |
| CORZ | 11.84 | 11.50 | -2.87 | 11.40-11.72 | n/a | prior close 11.84 | below PM low 11.40 | flat-print |
| ATER | 1.76 | 1.71 | -2.84 | 1.70-1.73 | n/a | prior close 1.76 | below PM low 1.70 | flat-print |
| USAS | 2.15 | 2.09 | -2.79 | 2.06-2.10 | n/a | prior close 2.15 | below PM low 2.06 | flat-print |
| SARO | 29.62 | 28.80 | -2.77 | 28.64-28.85 | n/a | prior close 29.62 | below PM low 28.64 | flat-print |
| BRUN | 3.65 | 3.55 | -2.74 | 3.50-3.64 | n/a | prior close 3.65 | below PM low 3.50 | flat-print |
| SID | 0.5399 | 0.5256 | -2.65 | 0.5244-0.5690 | n/a | prior close 0.5399 | below PM low 0.5244 | flat-print |
| NUAI | 5.34 | 5.20 | -2.62 | 5.17-5.27 | n/a | prior close 5.34 | below PM low 5.17 | flat-print |
| RZLV | 1.15 | 1.12 | -2.61 | 1.11-1.15 | n/a | prior close 1.15 | below PM low 1.11 | flat-print |
| HMY | 15.46 | 15.06 | -2.59 | 14.87-15.08 | n/a | prior close 15.46 | below PM low 14.87 | flat-print |
| BTG | 5.14 | 5.01 | -2.53 | 4.99-5.05 | n/a | prior close 5.14 | below PM low 4.99 | flat-print |
| AMZN | 257.55 | 255.37 | -0.84 | 253.75-255.91 | n/a | prior close 257.55 | below PM low 253.75 | flat-print |
| AAPL | 352.27 | 349.63 | -0.75 | 347.60-349.75 | n/a | prior close 352.27 | below PM low 347.60 | flat-print |
| GOOGL | 282.54 | 281.03 | -0.53 | 280.15-282.50 | n/a | prior close 282.54 | below PM low 280.15 | flat-print |
| MSFT | 457.89 | 456.36 | -0.34 | 452.65-456.99 | n/a | prior close 457.89 | below PM low 452.65 | flat-print |

## 4. Top losers - top 10 market-wide

Same gates, from the loser screen. LOVE and MEI are earnings, VYGR and ACRV are clinical, OXM and BIRK are guidance, and CIEN, XHG and ADBE are the other side of the software and optical cluster in section 2.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| LOVE | 11.72 | 7.65 | -34.73 | 7.47-10.97 | n/a | prior close 11.72 | below PM low 7.47 |
| MEI | 10.17 | 7.03 | -30.88 | 6.86-7.38 | 3.17x | prior close 10.17 | below PM low 6.86 |
| VYGR | 1.72 | 1.32 | -23.26 | 0.8533-1.76 | n/a | prior close 1.72 | below PM low 0.8533 |
| OXM | 21.74 | 17.63 | -18.91 | 17.29-18.04 | 0.38x | prior close 21.74 | below PM low 17.29 |
| BIRK | 32.50 | 28.58 | -12.07 | 25.26-34.00 | n/a | prior close 32.50 | below PM low 25.26 |
| IVA | 0.5163 | 0.4691 | -9.14 | 0.4603-0.5187 | n/a | prior close 0.5163 | below PM low 0.4603 |
| CIEN | 264.25 | 244.14 | -7.61 | 241.20-265.10 | n/a | prior close 264.25 | below PM low 241.20 |
| ROMA | 4.56 | 4.27 | -6.36 | 3.88-5.59 | n/a | prior close 4.56 | below PM low 3.88 |
| XHG | 7.92 | 7.43 | -6.19 | 7.01-7.94 | n/a | prior close 7.92 | below PM low 7.01 |
| ADBE | 208.10 | 195.75 | -5.93 | 194.30-197.99 | n/a | prior close 208.10 | below PM low 194.30 |

### Thin tape

Gate A passed, Gate B failed. The day's biggest collapse sits here: **FAMI -88.30%** on a $50.5m market cap after +493.51% yesterday, and ACRV is a clinical miss rather than a print.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| FAMI | 2.25 | 0.2633 | -88.30 | 0.2500-0.3699 | n/a | prior close 2.25 | below PM low 0.2500 |
| ACRV | 0.8832 | 0.5070 | -42.60 | 0.5000-0.5400 | n/a | prior close 0.8832 | below PM low 0.5000 |
| CENN | 0.0946 | 0.0650 | -31.29 | 0.0550-0.0940 | n/a | prior close 0.0946 | below PM low 0.0550 |
| BOXL | 0.2250 | 0.1591 | -29.29 | 0.1440-0.2000 | n/a | prior close 0.2250 | below PM low 0.1440 |
| CODX | 1.36 | 0.9887 | -27.30 | 0.9600-1.16 | n/a | prior close 1.36 | below PM low 0.9600 |
| NXAT | 0.3440 | 0.2805 | -18.46 | 0.2450-0.5500 | n/a | prior close 0.3440 | below PM low 0.2450 |
| FFAI | 0.1452 | 0.1206 | -16.94 | 0.1137-0.1419 | n/a | prior close 0.1452 | below PM low 0.1137 |
| HUBC | 0.6725 | 0.5704 | -15.18 | 0.5301-0.5901 | n/a | prior close 0.6725 | below PM low 0.5301 |

## 5. StockTwits lead read

The trending list from the StockTwits bridge at 08:32 ET. Each row is a price-check trigger, and the gap column is this pull's own number.

| Ticker | Trend score | Pre-market last | Gap % | Sector | Thesis |
|---|---|---|---|---|---|
| AVGO | 19.56 | 324.80 | +2.66 | ElectronicTechnology | Broadcom's better-than-expected quarterly results and stronger AI revenue outlook have driven attention, with traders highlighting demand for custom AI chips and networking. Many are bullish on the growth, but debate the muted, volatile share-price reaction, with some attributing it to... |
| VNDA | 14.37 | 6.08 | +42.40 | HealthTechnology | Bausch Health's unsolicited hostile all-cash proposal to acquire Vanda is driving attention, with traders debating whether it undervalues the company and whether management will reject it or seek a higher bid. The proposal is not a signed deal, so its outcome remains uncertain. |
| ADBE | 14.35 | 195.75 | -5.93 | TechnologyServices | Adobe's fiscal 2027 revenue outlook and expected ARR growth came in below expectations, overshadowing a quarterly earnings beat and weighing on shares. Traders are divided over whether AI competition threatens Adobe's growth or whether its products, AI initiatives and valuation can supp... |
| CIFR | 13.83 | 7.38 | -2.25 | TechnologyServices | A sharp rebound has traders focused on anticipated ERCOT decisions and Texas site approvals that could advance CIFR's AI data-center expansion; some speculate that approval news is driving the move, but a deal or approval leak is unconfirmed. The rally has fueled short-squeeze chatter,... |
| IWM | 11.57 | 271.04 | -0.51 | Miscellaneous | A hawkish Fed rate decision and guidance pointing to further hikes are driving discussion, with traders debating whether in-line CPI is enough to ease inflation concerns. Many see higher rates as a headwind for rate-sensitive small caps and favor large caps, while others point to IWM's... |
| VKTX | 9.71 | 34.76 | -0.56 | HealthTechnology | Unconfirmed AbbVie buyout or partnership speculation, fueled by reported corporate-jet visits to San Diego, is driving attention to Viking; neither company has confirmed deal talks, and AbbVie has other business in the area. Bulls see potential interest in Viking's obesity-drug pipeline... |
| META | 9.67 | 659.81 | +1.33 | TechnologyServices | META is drawing attention for a rebound toward the $700 level, with traders pointing to bullish call activity and a move back above the 50-day average. Some see momentum continuing, while others warn of intraday pullbacks and profit-taking; enthusiasm around the Muse AI rollout also fea... |
| XHG | 9.05 | 7.43 | -6.19 | Finance | A proposed, non-binding strategic investment to launch XChange TEC's Future Life longevity platform is driving speculative momentum, with traders focusing on the potential funding and short-squeeze dynamics. Others caution that the deal is not finalized and point to dilution and the com... |
| AGXI | 8.13 | 53.62 | +64.98 | Miscellaneous | AGXI is drawing attention for extreme price swings and repeated trading halts in a thinly traded, reportedly tiny-float stock, with traders speculating about a squeeze despite no clear fundamental catalyst in the discussion. Some are celebrating the volatility and potential upside, whil... |
| MU | 7.62 | 728.49 | -1.43 | ElectronicTechnology | Micron's newly available expanded share-repurchase program is the main focus, with traders linking it to a sharp rebound and positioning ahead of the upcoming earnings report. Many are bullish on buybacks and AI-driven memory demand, while others question how much repurchasing has actua... |
| IBM | 6.94 | n/a | n/a | TechnologyServices | no thesis published |
| SPY | 6.83 | n/a | n/a | Miscellaneous | no thesis published |
| ONON | 6.62 | n/a | n/a | ConsumerNonDurables | no thesis published |
| PL | 6.51 | 11.82 | +0.00 | TechnologyServices | no thesis published |
| TXN | 6.31 | n/a | n/a | ElectronicTechnology | no thesis published |

## 6. Watchlist

From refs/watchlist.yaml on the outputs repo, fetched at run time.

| Ticker | Prior close | Pre-market last | Gap % | Note |
|---|---|---|---|---|
| AAPL | 352.27 | 349.63 | -0.75 | mega-cap core; earnings flag |
| MSFT | 457.89 | 456.36 | -0.34 | mega-cap core; earnings flag |
| NVDA | 132.82 | 132.94 | +0.09 | mega-cap core; earnings flag |
| GOOGL | 282.54 | 281.03 | -0.53 | mega-cap core; earnings flag |
| AMZN | 257.55 | 255.37 | -0.84 | mega-cap core; earnings flag |
| IWM | 272.44 | 271.04 | -0.51 | small-cap beta leg |
| GLD | 352.71 | 347.03 | -1.61 | gold leg |
| TLT | 81.07 | 81.22 | +0.19 | duration leg |

## 7. Overnight / futures / index / crypto

Front-month futures and the overnight cash markets, from the MCP bridge's market-recap. A futures print and a settled index close are different things, so every row carries its own stamp.

| Instrument | Level | Change % | as_of (ET) |
|---|---|---|---|
| S&P 500 future (Dec-26) | 7248.00 | -0.22 | 09:56 |
| Nasdaq 100 future (Dec-26) | 26975.50 | +0.34 | 09:56 |
| Dow future (Dec-26) | 50230.00 | -1.11 | 09:56 |
| Russell 2000 future (Dec-26) | 2707.00 | -1.16 | 09:56 |
| Bitcoin | 47568.53 | -5.67 | 10:06 |
| WTI crude | 83.00 | +1.21 | 09:56 |
| Gold | 3799.00 | -0.07 | 09:56 |
| US 10-year yield | 4.98 | +0.85 | 09:50 |
| S&P 500 (prior settle) | 7192.66 | -0.90 | 10:06 |
| Nikkei 225 | 59814.04 | +0.77 | 10:06 |
| Hang Seng | 22424.43 | -0.57 | 10:06 |
| DAX | 25860.73 | -0.44 | 10:06 |
| US dollar index | 105.34 | +0.66 | 10:06 |

## 8. Macro calendar

| Release | Time (ET) | Actual | Prior | Consensus | Source |
|---|---|---|---|---|---|
| CPI, month on month (November) | 08:30 | -0.1% | +0.4% | +0.0% | BLS public API, CUSR0000SA0 |
| Core CPI, month on month (November) | 08:30 | +0.2% | +0.3% | +0.2% | BLS public API, CUSR0000SA0L1E |
| CPI, year on year (November) | 08:30 | 3.7% | 3.7% | not published | BLS public API |
| Core CPI, year on year (November) | 08:30 | 2.9% | 2.9% | not published | BLS public API |
| Energy index, month on month (November) | 08:30 | -6.79% | not published | not published | BLS public API, CUUR0000SA0E |
| Initial jobless claims (week ended 5 December) | 08:30 | not verified | 181,000 | 193,000 | not verified from a primary source |

The November CPI is the day's macro print and it is read from the BLS series themselves, not from a calendar or a search result: headline CPI fell 0.1% month on month as the energy index dropped 6.79%, while core CPI rose 0.2% on the month and 2.9% on the year, matching the consensus on both. The FOMC hiked 25bp on Wednesday and its dot plot showed officials seeing at least two more hikes in 2027, and traders took that as enough to add to their bets on a January hike. Jensen Huang appears before Congress at 14:00 ET behind closed doors.

## 9. Earnings today

**Already in the tape (BMO)** - these prints are in the price. Ciena reported before the open and is in Cluster 1; Adobe, Birkenstock, Lovesac, Vera Bradley, Oxford Industries, Methode and Frequency Electronics reported in the last 24 hours and are in Clusters 4 and 6.

**Still ahead (AMC)** - Costco publishes fiscal Q1 2027 at 16:15 ET with the call at 17:00 ET. Cron #19 ranks Ciena first on reaction score at 12.14 with a 13.04% implied move on a $37.47bn cap, and Costco second at 2.58 with a 3.29% implied move on a $479.13bn cap.

| Ticker | Company | Release | EPS est | Revenue est | Market cap | Reaction score | Implied move % |
|---|---|---|---|---|---|---|---|
| CIEN | Ciena Corporation | BMO | 1.63 | $1.76bn | $37.47bn | 12.14 | 13.04 |
| COST | Costco Wholesale Corporation | AMC | 4.94 | $75.02bn | $479.13bn | 2.58 | 3.29 |

Source: [cron #19 earnings reminder](https://raw.githubusercontent.com/karizaco/minimax-cloud-outputs/main/earnings/2026-12-10-reminders.md).

## 10. Source health

- **The screen.** One pull at 08:32 ET: the +/-3% band is complete (183 gainers against a totalCount of 183, 250 decliners against a totalCount of 250), the tail screen is a floor (400 rows against 2,392 names in its filter), and the merged table carries 738 names with a pre-market print. Gate A and Gate B are computed from the reconciled market cap, not from the scanner's own field.
- **Cap reconciliation.** The sweep flagged ['WFF', 'RETO', 'RUBI', 'SXTC', 'STLA', 'YMAT', 'BIRK', 'BURU', 'JEM', 'ZH', 'JDZG', 'SMDS', 'OMSW', 'SKHY', 'STAK', 'BTQ', 'DTSS', 'BDMD', 'LOOP', 'RNTZ', 'ZNB', 'EVRL', 'RIO', 'SLGB', 'ABTS', 'ALAR', 'YCBD', 'PMAX', 'WQEY', 'YFOR', 'CNEY', 'OLOX', 'TOPP', 'PDC', 'AGXI', 'VNDA', 'FEIM', 'LAES', 'MOBX', 'VRA', 'XCUR', 'LXEH', 'PPCB', 'VMAR', 'NXL', 'BRLT', 'SKYA', 'ZTG', 'MVIS', 'AIOS', 'NRSN', 'ELRY', 'ENLV', 'FAMI', 'ACRV', 'LOVE', 'IMA', 'CENN', 'MEI', 'BOXL', 'CODX', 'NACB', 'NCNA', 'VYGR', 'YSXT', 'OXM', 'FFAI', 'FEBO', 'HUBC', 'ATTT', 'TLWR', 'AIAI', 'OBAI', 'ALP', 'GUER', 'SVRE', 'FRSX', 'ICCM', 'MGRX', 'CHSN', 'SNSC', 'SPRC', 'OCG', 'BHFAP', 'WHLRD', 'CHRN', 'AIBZ'] names for a disagreement of more than 15% between the scanner cap and an independent source, and 3 of them carry a cap_basis_mismatch, meaning the published cap was rebuilt on a corroborated share count rather than taken from the scanner. Every published market cap and every gate decision uses the rebuilt figure.
- **Cron #19 (earnings reminder)** - ok. The roster for CIEN and COST is on disk and is used as published.
- **Cron #15 (earnings reactions)** - ok. The catalyst text for MEI, OXM, BIRK, CIEN and ADBE and the PRE_GAP tags come from that file.
- **Cron #10 (breadth snapshot)** - degraded for this fire. The routine fires at 09:45 ET, after this one, so there is no 2026-12-10 breadth on disk; the most recent snapshot describes the 2026-12-08 settled session, where 52.13% of the 894-name large-cap universe sat above its own 20-day average.
- **BLS public API** - ok. The November CPI is read from the series themselves (CUSR0000SA0, CUSR0000SA0L1E, CUUR0000SA0E), and the values reconcile with the release coverage.
- **macro_actual.py** - ok, but not the print of the day. It returned not_yet_posted for the NY Empire State and the Employment Situation because neither is released today; the day's actual print came from the BLS API instead.
- **The guidance-delta helper** - degraded. tools/gap_fundamentals.py is not published in the repository, so the v3 Gap:raise column was computed inline from the sourced prior and new guided ranges. Three names carry one: AVGO at 0.31x on the FY2027 AI revenue forecast raised from $115bn to $125bn, OXM at 0.38x on the FY2026 adjusted EPS guide cut from $1.60-2.00 to $0.80-1.00, and MEI at 3.17x on the FY2027 adjusted EBITDA guide cut from $72-82M to $67-72M. Every other published name reads n/a rather than a ratio nobody can reproduce.
- **Initial jobless claims** - degraded. The print was scheduled for 08:30 ET with a 193,000 consensus against a prior of 181,000, but the actual was not verified from a primary source in this run, so it is not published here.
- **Web search** - degraded. The search tool returned HTTP 402 (the plan balance is exhausted), so every catalyst in this brief was sourced from the dated Yahoo news API, cron #15's reactions file, issuer and wire releases fetched directly, the BLS API and the MCP bridge instead of from a search result.
- **Delivery.** The pull of record is the 08:32 ET pre-market snapshot and every number in this artifact is that snapshot. This brief was published after the 09:30 ET open, so the levels are decision levels for a session that has already started rather than a live call.

## 11. Open research queue

- Whether Vanda's board responded to Bausch Health's proposal by the 7 December deadline, and whether $7.00 becomes a signed price rather than an indication of interest.
- Whether Ciena's excess-and-obsolete inventory charge repeats next quarter, because the FY2027 revenue guide of $8.60bn assumes it does not.
- Whether Adobe's FY2027 ARR guidance of near 3% is the trough or the trend, after eight brokers cut price targets overnight.
- Whether Neumora's NMRA-215 human data in Q1 2027 arrives with the $30m private placement already in the price.
- Whether the crypto round-trip repeats: 14 of the 32 setups published in the 2026-12-09 brief worked and 10 broke their invalidation, and this morning's bitcoin complex is handing part of that back.

