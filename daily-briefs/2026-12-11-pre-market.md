---
date: 2026-12-11
cron: 26-agentic-pre-market-brief
contract: premarket-brief-artifact-v3
fire_time_et: 2026-12-11 08:30
snapshot_et: 08:32
source: TradingView america scanner (one pull, 787 names) + MCP-bridge market-recap + cron #15 reactions file + issuer and wire releases
status: ok
themes: 5
up_3pct: 227
down_3pct: 282
screen_complete: true
tail_tier: premarket-brief-tail-v1
tail_rows: 37
degraded_sources: 3
---

# Agentic pre-market brief - 2026-12-11

**DEGRADED 3 · US pre-market brief 2026-12-11 · tail tier is a floor, no 08:30 macro print**

One pull at 08:32 ET, and the tape is one macro trade: WTI crude fell 4.85% to $77.94 after the House of Representatives backed a resolution to stop US-Israeli military action against Iran unless Congress authorizes hostilities, the airline complex bought the fuel relief, the energy complex sold it, and the S&P 500 future sits at +0.08% after Thursday's -2.91% session. Every percentage, price and level below comes from that single pull; the companion screen is daily-briefs/2026-12-11-pre-market.csv on the outputs repo, 787 rows, one per security the screen saw with a pre-market print.

## Bottom line

1. **The one setup** - Nothing qualified on the filter this morning. The closest is **CORT +24.56%**: the FDA extended relacorilant's PDUFA target action date by 90 days to 17 March 2027, the book is 5.95% of ADV on a $7.56bn cap, but the print is 9.46% off its $95.00 pre-market high, so the gap has already given most of itself back.
2. **The one risk** - Crude at $77.94, -4.85% overnight, on the House vote to curb the Iran war. The airline bid is levered to exactly that geopolitical premium, and a Senate defeat or an Iranian response puts it back into the barrel within hours.
3. **The one thing to watch** - UAL at 107.05 against its 103.25 pre-market low. The stock is 0.64% off its 107.74 high on a 1.34% book, so the airline move is priced rather than built; a break of 103.25 says the fuel relief is being discounted.

## Yesterday's brief - what happened

Reviewed the **2026-12-10** pre-market brief. "Yesterday's close" is the close of the last completed regular session (**2026-12-10**); "Today's move" is that session's % change vs its own prior close. "Thesis held?" is tested against the invalidation level the 2026-12-10 brief published, across every session from 2026-12-10 to 2026-12-10: **WORKED** = the invalidation held, the setup's trigger was reached and the session moved with it, **HELD** = the invalidation held and the session moved with the setup but the trigger could not be resolved, **SURVIVED** = the invalidation held but the trigger was never reached, so the setup never activated, **BROKE** = the level was traded through, **PARTIAL** = the level held but the session moved against it, **UNJUDGED** = no level or no price. Price cross-check: closes agree with the 2026-12-10 post-market brief.

| Name | Setup (yesterday) | Yesterday's close | Today's move | Thesis held? |
|---|---|---|---|---|
| NVDA | Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q | 125.57 | -5.46 | BROKE (the 132.82 invalidation was traded through on 2026-12-10) |
| SNDK | Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q | 85.43 | -8.55 | BROKE (the 89.71 invalidation was traded through on 2026-12-10) |
| BIRK | Cluster 4 - Consumer and apparel: guidance cuts across the discretionary complex | 25.01 | -23.05 | BROKE (the 25.26 invalidation was traded through on 2026-12-10) |
| AVGO | Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q | 322.66 | +1.99 | WORKED (the 316.37 invalidation held, the 324.96 pre-market-high break was reached on 2026-12-10, and the session moved with the setup) |
| MU | Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q | 709.77 | -3.97 | BROKE (the 714.5 invalidation was traded through on 2026-12-10) |
| MSTR | Cluster 5 - The bitcoin complex gives the week back | 64.33 | -8.23 | BROKE (the 65.58 invalidation was traded through on 2026-12-10) |
| ZH | Cluster 6 - Small-cap hardware and unsourced squeezes | 3.14 | +8.28 | SURVIVED (the 2.9 invalidation held but the 3.47 pre-market-high break was never reached - the setup never activated) |
| MARA | Cluster 5 - The bitcoin complex gives the week back | 5.08 | -7.97 | BROKE (the 5.19 invalidation was traded through on 2026-12-10) |
| BMNR | Cluster 5 - The bitcoin complex gives the week back | 11.65 | -6.80 | BROKE (the 11.93 invalidation was traded through on 2026-12-10) |
| ASST | Cluster 5 - The bitcoin complex gives the week back | 9.35 | -11.17 | BROKE (the 9.82 invalidation was traded through on 2026-12-10) |
| ADBE | Cluster 1 - Software and optical: two guidance cuts in one tape | 204.02 | -1.96 | PARTIAL (the 194.3 invalidation held but the session moved against the setup) |
| CIEN | Cluster 1 - Software and optical: two guidance cuts in one tape | 233.57 | -11.61 | BROKE (the 241.2 invalidation was traded through on 2026-12-10) |
| XHG | Cluster 1 - Software and optical: two guidance cuts in one tape | 2.90 | -63.38 | BROKE (the 7.01 invalidation was traded through on 2026-12-10) |
| TSM | Cluster 2 - AI hardware: Broadcom beats, Nvidia files the delayed 10-Q | 324.26 | -5.03 | BROKE (the 335.81 invalidation was traded through on 2026-12-10) |
| COIN | Cluster 5 - The bitcoin complex gives the week back | 100.59 | -6.33 | BROKE (the 102.5 invalidation was traded through on 2026-12-10) |
| FIG | Cluster 1 - Software and optical: two guidance cuts in one tape | 15.55 | -8.85 | BROKE (the 16.42 invalidation was traded through on 2026-12-10) |
| RIOT | Cluster 5 - The bitcoin complex gives the week back | 17.81 | -5.67 | BROKE (the 18.13 invalidation was traded through on 2026-12-10) |
| CLSK | Cluster 5 - The bitcoin complex gives the week back | 5.13 | -3.75 | BROKE (the 5.08 invalidation was traded through on 2026-12-10) |
| WYFI | Cluster 1 - Software and optical: two guidance cuts in one tape | 8.34 | -5.23 | BROKE (the 8.44 invalidation was traded through on 2026-12-10) |
| AGXI | Cluster 6 - Small-cap hardware and unsourced squeezes | 34.00 | +4.62 | SURVIVED (the 32.5 invalidation held but the 95 pre-market-high break was never reached - the setup never activated) |
| VNDA | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 5.62 | +31.62 | SURVIVED (the 4.27 invalidation held but the 6.29 pre-market-high break was never reached - the setup never activated) |
| FEIM | Cluster 6 - Small-cap hardware and unsourced squeezes | 78.63 | +29.45 | WORKED (the 60.74 invalidation held, the 77.22 pre-market-high break was reached on 2026-12-10, and the session moved with the setup) |
| ACIU | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 2.00 | -2.44 | BROKE (the 2.05 invalidation was traded through on 2026-12-10) |
| LAES | Cluster 6 - Small-cap hardware and unsourced squeezes | 3.39 | +10.78 | WORKED (the 3.06 invalidation held, the 3.86 pre-market-high break was reached on 2026-12-10, and the session moved with the setup) |
| MOBX | Cluster 6 - Small-cap hardware and unsourced squeezes | 2.10 | +20.00 | SURVIVED (the 1.75 invalidation held but the 2.45 pre-market-high break was never reached - the setup never activated) |
| VRA | Cluster 4 - Consumer and apparel: guidance cuts across the discretionary complex | 6.11 | +15.50 | WORKED (the 5.29 invalidation held, the 6.44 pre-market-high break was reached on 2026-12-10, and the session moved with the setup) |
| NMRA | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 0.2790 | -7.62 | BROKE (the 0.3023 invalidation was traded through on 2026-12-10) |
| FAMI | Cluster 6 - Small-cap hardware and unsourced squeezes | 0.2800 | -87.56 | PARTIAL (the 0.25 invalidation held but the session moved against the setup) |
| ACRV | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 0.3900 | -55.83 | BROKE (the 0.5 invalidation was traded through on 2026-12-10) |
| LOVE | Cluster 4 - Consumer and apparel: guidance cuts across the discretionary complex | 5.83 | -50.26 | BROKE (the 7.47 invalidation was traded through on 2026-12-10) |
| IMA | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 3.07 | -22.67 | PARTIAL (the 2.67 invalidation held but the session moved against the setup) |
| VYGR | Cluster 3 - Biotech: an unsolicited bid, a licence and a failed readout | 1.14 | -33.72 | PARTIAL (the 0.8533 invalidation held but the session moved against the setup) |
| OXM | Cluster 4 - Consumer and apparel: guidance cuts across the discretionary complex | 22.99 | +5.75 | HELD (the 17.29 invalidation held and the session moved with the setup) |

## 1. TL;DR

**Five themes carry the tape, and four of them are the same macro trade.**

- **Cluster 1 - Airlines buy the oil collapse.** **UAL +4.80%**, **RYAAY +6.05%**, **JBLU +5.94%**, **AAL +4.83%** and **LUV +3.40%** on WTI at $77.94, -4.85% overnight, after the House backed a resolution to curb US-Israeli action against Iran.
- **Cluster 2 - Healthtech.** **CORT +24.56%** on a 90-day PDUFA extension for relacorilant, **VNDA +4.19%** on Bausch Health's $7.00 per share cash proposal, and **ARTV +19.34%** with no driver on file.
- **Cluster 3 - Earnings reactions.** **SFIX +18.47%** and **MITK +7.23%** on beats, **PL -13.92%** and **RH -6.76%** on guidance cuts, and **GME -13.87%** on a plan to sell up to 600 million shares.
- **Cluster 4 - Energy and tankers pay for the oil collapse.** **SSL -9.58%**, **NAT -6.95%**, **EQNR -4.77%**, **BP -4.52%** and **SHEL -4.00%** lower with the barrel.
- **Cluster 5 - Software, internet and China bid with no sourced driver.** **LI +5.96%**, **APP +4.79%**, **NET +4.36%**, **ABNB +4.23%** and **BIDU +4.11%** are up together, and nothing in this run's sources explains the group.

**The rest of the tape is unclustered.** The two biggest prints on the screen are micro-caps - **TRNR +110.06%** on a $580,081 market cap and **XTLB +49.18%** on $4.5m - and neither carries a driver in this run. The gold miners are up without an explanation either: **GFI +4.10%** on a $33.2bn cap and **USAS +3.90%**, with gold itself only +0.11%.

**Watchlist.** The published eight-name watchlist is flat: AAPL -0.08%, MSFT -0.48%, NVDA +0.32%, GOOGL -1.73%, AMZN +0.38%, IWM -0.01%, GLD +0.90% and TLT -0.09%. No watchlist name sits inside a theme, and no watchlist name is a setup.

**The post-open limit.** Most of the day's biggest moves happen after the open - 71% of every session's 20%+ moves over seven sessions - so this brief cannot name them. What it can do is publish the levels that decide the ones already visible.

## 2. Theme clusters

### Cluster 1 - Airlines buy the oil collapse

**Leader: **UAL +4.80%**** (prior close 102.15, pre-market 107.05, range 103.25-107.74, $33.2bn cap, 64,362 pre-market shares = 1.34% of ADV). WTI crude fell 4.85% to $77.94 and the front-month Brent contract 4.6% to $86.06 after the House of Representatives backed a resolution to stop US-Israeli military action against Iran unless Congress authorizes hostilities, with Reuters attributing the fall to the erosion of a geopolitical risk premium that has underpinned crude since March, and both benchmarks on track for a second weekly decline of roughly 7%. Jet fuel is one of the largest operating costs in the carrier model, and the repricing was broad rather than name-specific: UAL is the only airline still within 1% of its pre-market high, and the biggest book in the group belongs to **AAL +4.83%** at 1,897,657 shares, 3.07% of ADV.

**The widest gap in the group is **RYAAY +6.05%**** (prior close 55.67, pre-market 59.04, range 57.11-59.70, $28.4bn cap, 31,038 pre-market shares = 2.49% of ADV), the Ryanair ADR. **JBLU +5.94%** (prior close 3.20, pre-market 3.39, $1.2bn cap) and **LUV +3.40%** (prior close 40.94, pre-market 42.33, $20.0bn cap) complete the set, with **ALK +4.38%**, **ULCC +4.35%** and **DAL +3.92%** behind them. The books are thin across the whole complex - no airline in the group is above 3.07% of ADV - so this is a repricing of the fuel line, not a market in any of these names.

Sources: [Reuters on the House vote and the oil fall](https://reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/), [WSJ on Brent and WTI](https://www.wsj.com/business/energy-oil/oil-tumbles-amid-broader-risk-off-mood-supply-outlook-5d2fd3b0), [CNBC oil wrap](https://www.cnbc.com/2026/12/11/oil-price-today-wti-brent.html), [Investing.com on the airline move](https://www.investing.com/news/stock-market-news/why-is-united-airlines-stock-surging-today-93CH-5081918).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| RYAAY | 55.67 | 59.04 | +6.05 | 57.11-59.70 | n/a | prior close 55.67 | back to/below prior close 55.67 |
| JBLU | 3.20 | 3.39 | +5.94 | 3.24-3.45 | n/a | prior close 3.20 | back to/below prior close 3.20 |
| AAL | 11.82 | 12.39 | +4.83 | 11.87-12.60 | n/a | prior close 11.82 | back to/below prior close 11.82 |
| UAL | 102.15 | 107.05 | +4.80 | 103.25-107.74 | n/a | prior close 102.15 | back to/below prior close 102.15 |
| ALK | 35.06 | 36.60 | +4.38 | 35.81-37.06 | n/a | prior close 35.06 | back to/below prior close 35.06 |
| ULCC | 8.05 | 8.40 | +4.35 | 8.08-8.50 | n/a | prior close 8.05 | back to/below prior close 8.05 |
| DAL | 80.16 | 83.30 | +3.92 | 80.76-83.62 | n/a | prior close 80.16 | back to/below prior close 80.16 |
| LUV | 40.94 | 42.33 | +3.40 | 41.18-42.91 | n/a | prior close 40.94 | back to/below prior close 40.94 |

### Cluster 2 - Healthtech: a PDUFA extension, a cash bid and an unsourced squeeze

**Leader: **CORT +24.56%**** (prior close 69.05, pre-market 86.01, range 61.12-95.00, $7.6bn cap, 67,648 pre-market shares = 5.95% of ADV). Corcept announced at 08:00 ET that the FDA has extended the PDUFA target action date for its relacorilant NDA in hypercortisolism by 90 days, to 17 March 2027, after a complete response letter on 30 December 2025 and a resubmission on 17 June 2026. A delay is what the headline says and the tape is what it is: the name traded 61.12 to 95.00 pre-market, a 55% band, and now sits 9.46% off that high - the market read the extension as the removal of a December decision that could have been a second rejection, and it did not read it as good news.

****VNDA +4.19%**** (prior close 5.62, pre-market 5.85, range 5.63-5.92, $339.5m cap, 229,400 pre-market shares = 10.19% of ADV) is the cash-bid leg. Bausch Health made public on 10 December the non-binding proposal it submitted on 30 November to acquire Vanda for $7.00 per share in cash, a 66% premium to Vanda's 30 November close and 80% to its 30-day VWAP, with confirmatory diligence to be completed in 30 days and definitive documentation negotiated in parallel. The stock is still below the bid.

**The unsourced half of the cluster.** **ARTV +19.34%** (prior close 3.93, pre-market 4.69, range 4.05-4.90, $194.3m cap, 3,299,427 pre-market shares = 335.26% of ADV) is the second largest move on the screen with no driver in this run's sources, and its book is a fraction of a percent of the average. **RANI +11.54%** (prior close 0.6230, pre-market 0.6949, $86.9m cap) is the same story. **SNN +3.84%** and **OCGN -3.67%** round out the group with nothing sourced. Sources: [Corcept's release on the PDUFA extension](https://stockanalysis.com/news/pr/366861-corcept-receives-extension-of-fda-review-period-for-its-new-drug-application-for-relacorilant-to-treat-patients-with-hypercortisolism/), [Seeking Alpha on the extension](https://www.seekingalpha.com/news/4681597-corcept-stock-rises-despite-fda-review-delay), [Bausch Health's proposal for Vanda](https://ir.bauschhealth.com/news-releases/2026/12-10-2026-130319477).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| CORT | 69.05 | 86.01 | +24.56 | 61.12-95.00 | n/a | prior close 69.05 | back to/below prior close 69.05 |
| ARTV | 3.93 | 4.69 | +19.34 | 4.05-4.90 | n/a | prior close 3.93 | back to/below prior close 3.93 |
| RANI | 0.6230 | 0.6949 | +11.54 | 0.6301-0.6980 | n/a | prior close 0.6230 | back to/below prior close 0.6230 |
| VNDA | 5.62 | 5.85 | +4.19 | 5.63-5.92 | n/a | $7.00 per share (Bausch Health cash proposal) | back to/below prior close 5.62 |
| SNN | 30.49 | 31.66 | +3.84 | 31.31-31.70 | n/a | prior close 30.49 | back to/below prior close 30.49 |
| OCGN | 1.09 | 1.05 | -3.67 | 1.02-1.06 | n/a | prior close 1.09 | below PM low 1.02 |

### Cluster 3 - Earnings reactions: two beats and two guidance cuts

**Leader: **SFIX +18.47%**** (prior close 2.22, pre-market 2.63, range 2.48-2.68, $296.6m cap, 250,626 pre-market shares = 12.35% of ADV). Stitch Fix reported first-quarter fiscal 2027 revenue of $329.4m, above the $323m-$328m it had guided to, with adjusted EBITDA of $6.1m against a $3m-$6m guide and gross margin up 40 basis points on the year. The fiscal 2027 revenue outlook of $1.310bn-$1.360bn is unchanged from September, and the second quarter is guided to $340m-$345m of revenue and $12m-$15m of adjusted EBITDA - so the move is a beat, not a raise, and the gap is 1.75% off its pre-market high.

****MITK +7.23%**** (prior close 16.60, pre-market 17.80, range 17.11-18.00, $749.0m cap, 23,262 pre-market shares = 3.59% of ADV) is the guidance case: Mitek reported fiscal 2026 revenue of $200.6m, up 12%, with adjusted EPS of $1.16, and guided fiscal 2027 revenue to $209m-$219m against $197.6m of consensus, with the first quarter at $51m-$53m against $48.45m expected.

**The other side of the ledger is the same tape.** **PL -13.92%** (prior close 12.36, pre-market 10.64, $4.5bn cap, 766,242 pre-market shares = 9.19% of ADV) grew third-quarter revenue 32% to $107.1m and then narrowed its fiscal 2027 revenue outlook to $430m-$435m from $430m-$441m, citing satellite delivery timing. The Gap:raise column is the point: the guide moved 0.69% at the midpoint and the gap is 20.17x that, a RE-RATING rather than a repricing. **RH -6.76%** (prior close 83.29, pre-market 77.66, $1.6bn cap) reported a $7.81m net loss against $1.83 of net income a year earlier on $909.12m of revenue and cut its fiscal 2026 outlook to 2.7%-3.2% revenue growth and a 12.7%-13.2% adjusted EBITDA margin. **GME -13.87%** (prior close 25.23, pre-market 21.73, $12.7bn cap, 711,125 pre-market shares = 10.42% of ADV) is not an earnings print at all: the board approved a plan to sell up to 600 million shares and the stock fell 12.8% in overnight trading. **TRLV +6.29%** and **QMCO +6.37%** carry no sourced driver. Sources: [Stitch Fix's Q1 FY2027 release](https://investors.stitchfix.com/news-events/press-releases/news-details/2026/Stitch-Fix-Announces-First-Quarter-of-Fiscal-Year-2027-Financial-Results/default.aspx), [Mitek's results and guidance](https://sg.finance.yahoo.com/news/mitek-systems-jumps-strong-revenue-221003664.html), [Planet's Q3 FY2027 release](https://investors.planet.com/news/news-details/2026/Planet-Reports-Financial-Results-for-Third-Quarter-of-Fiscal-Year-2027/default.aspx), [Planet's narrowed guidance](https://www.gurufocus.com/news/9252328/planet-labs-narrows-fiscal-2027-revenue-guidance-on-dec-10), [RH's updated outlook](https://ir.rh.com/financials-filings/sec-filings/content/0001104659-26-136259/rh-ex99d2.htm), [GameStop's share sale plan](https://www.benzinga.com/markets/equities/26/12/64064469/gamestop-shares-plunge-overnight-trading-600-million-share-offering).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| SFIX | 2.22 | 2.63 | +18.47 | 2.48-2.68 | n/a | prior close 2.22 | back to/below prior close 2.22 |
| PL | 12.36 | 10.64 | -13.92 | 10.24-11.00 | 20.17x RE-RATING | prior close 12.36 | below PM low 10.24 |
| GME | 25.23 | 21.73 | -13.87 | 21.23-22.05 | n/a | prior close 25.23 | below PM low 21.23 |
| MITK | 16.60 | 17.80 | +7.23 | 17.11-18.00 | n/a | prior close 16.60 | back to/below prior close 16.60 |
| RH | 83.29 | 77.66 | -6.76 | 70.53-77.66 | n/a | prior close 83.29 | below PM low 70.53 |
| QMCO | 15.71 | 16.71 | +6.37 | 15.44-16.90 | n/a | prior close 15.71 | back to/below prior close 15.71 |
| TRLV | 8.73 | 9.28 | +6.29 | 9.03-9.35 | n/a | prior close 8.73 | back to/below prior close 8.73 |

### Cluster 4 - Energy and tankers pay for the oil collapse

**Leader: **SSL -9.58%**** (prior close 11.79, pre-market 10.66, range 10.49-10.75, $7.5bn cap, 36,543 pre-market shares = 2.33% of ADV), Sasol. The driver is the same print that lifted the airlines: crude at $77.94, down 4.85% on a thinner geopolitical risk premium. **TTE -3.27%** (prior close 85.82, pre-market 83.01, $191.6bn cap) is the largest name in the group, and the tanker complex is the most exposed part of it: **NAT -6.95%** at $1.5bn cap, **FRO -4.35%** at $10.7bn cap and **HAFN -4.08%** at $5.2bn cap all fell with the fuel bill they sell into.

**The majors follow.** **EQNR -4.77%** ($93.5bn cap), **BP -4.52%** ($113.7bn cap), **SHEL -4.00%** ($274.3bn cap) and **OXY -3.62%** ($52.6bn cap) are the four largest caps in the group, and **KOS -5.10%**, **PTEN -4.07%**, **VG -3.96%**, **TRMD -3.94%** and **ECO -3.55%** complete it. Sources: [Reuters on the crude fall](https://reuters.com/world/middle-east/oil-falls-after-us-house-vote-curb-iran-war-netanyahu-ouster-2026-12-11/), [WSJ on Brent and WTI](https://www.wsj.com/business/energy-oil/oil-tumbles-amid-broader-risk-off-mood-supply-outlook-5d2fd3b0).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| SSL | 11.79 | 10.66 | -9.58 | 10.49-10.75 | n/a | prior close 11.79 | below PM low 10.49 |
| NAT | 7.22 | 6.72 | -6.95 | 6.70-6.91 | n/a | prior close 7.22 | below PM low 6.70 |
| KOS | 1.57 | 1.49 | -5.10 | 1.49-1.53 | n/a | prior close 1.57 | below PM low 1.49 |
| EQNR | 39.41 | 37.53 | -4.77 | 37.40-37.73 | n/a | prior close 39.41 | below PM low 37.40 |
| BP | 44.23 | 42.23 | -4.52 | 42.08-42.56 | n/a | prior close 44.23 | below PM low 42.08 |
| FRO | 47.84 | 45.76 | -4.35 | 45.75-46.84 | n/a | prior close 47.84 | below PM low 45.75 |
| HAFN | 9.80 | 9.40 | -4.08 | 9.38-9.65 | n/a | prior close 9.80 | below PM low 9.38 |
| PTEN | 10.32 | 9.90 | -4.07 | 9.74-10.01 | n/a | prior close 10.32 | below PM low 9.74 |
| SHEL | 97.87 | 93.96 | -4.00 | 93.56-94.64 | n/a | prior close 97.87 | below PM low 93.56 |
| VG | 11.40 | 10.95 | -3.96 | 10.92-11.14 | n/a | prior close 11.40 | below PM low 10.92 |
| TRMD | 37.77 | 36.28 | -3.94 | 36.25-36.95 | n/a | prior close 37.77 | below PM low 36.25 |
| OXY | 52.58 | 50.68 | -3.62 | 50.67-51.56 | n/a | prior close 52.58 | below PM low 50.67 |
| ECO | 85.57 | 82.53 | -3.55 | 82.15-83.67 | n/a | prior close 85.57 | below PM low 82.15 |
| TTE | 85.82 | 83.01 | -3.27 | 82.59-83.40 | n/a | prior close 85.82 | below PM low 82.59 |

### Cluster 5 - Software, internet and China bid with no sourced driver

**Leader: **LI +5.96%**** (prior close 10.65, pre-market 11.29, range 11.05-11.29, $10.9bn cap, 49,163 pre-market shares = 1.37% of ADV). Nothing in this run's sources explains the group. The largest caps are **APP +4.79%** at $145.2bn, **NET +4.36%** at $117.8bn and **ABNB +4.23%** at $109.8bn, with **BIDU +4.11%** at $21.3bn cap, **MICC +4.43%** at $12.0bn cap and **NIO +4.06%** at $5.7bn cap behind them. The books are the thinnest on the tape - 0.39% of ADV for **ABNB +4.23%** and 0.91% for **APP +4.79%** - so the group is being marked on a quote, not on a market.

****CIFR +4.27%**** (prior close 7.38, pre-market 7.70, $3.4bn cap) is the one crypto-linked name in the group, and bitcoin is at $46,734.86, -0.30% overnight, which does not explain a +4.27% move on its own. **NCLH +4.06%** and **DDI +3.83%** close the cluster. The StockTwits lead read below carries the social thesis on the group: the top trending name on the platform is a mega-cap software name and its thesis is a rate-driven selloff, which is the group's own story running backwards this morning. Sources: [cron #15 earnings reactions](https://raw.githubusercontent.com/karizaco/minimax-cloud-outputs/main/earnings/2026-12-11-reactions.md), [market snapshot via the bridge](https://api.coingecko.com/api/v3/simple/price).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| LI | 10.65 | 11.29 | +5.96 | 11.05-11.29 | n/a | prior close 10.65 | back to/below prior close 10.65 |
| APP | 438.37 | 459.38 | +4.79 | 430.66-460.55 | n/a | prior close 438.37 | back to/below prior close 438.37 |
| MICC | 19.66 | 20.53 | +4.43 | 20.51-21.37 | n/a | prior close 19.66 | back to/below prior close 19.66 |
| NET | 330.87 | 345.29 | +4.36 | 334.92-349.25 | n/a | prior close 330.87 | back to/below prior close 330.87 |
| CIFR | 7.38 | 7.70 | +4.27 | 7.32-7.77 | n/a | prior close 7.38 | back to/below prior close 7.38 |
| ABNB | 184.07 | 191.85 | +4.23 | 187.65-191.85 | n/a | prior close 184.07 | back to/below prior close 184.07 |
| BIDU | 61.57 | 64.10 | +4.11 | 63.05-64.10 | n/a | prior close 61.57 | back to/below prior close 61.57 |
| NIO | 2.48 | 2.58 | +4.06 | 2.54-2.59 | n/a | prior close 2.48 | back to/below prior close 2.48 |
| NCLH | 18.74 | 19.50 | +4.06 | 18.71-19.62 | n/a | prior close 18.74 | back to/below prior close 18.74 |
| DDI | 15.39 | 15.98 | +3.83 | 14.80-15.98 | n/a | prior close 15.39 | back to/below prior close 15.39 |

## 3. Pre-market gaps - top 25 market-wide

Gate A (pre-market volume at or above 100,000 shares, or a $200m cap with 10,000 pre-market shares) and Gate B ($100m cap on the reconciled market cap) both applied. Only 49 gainers clear both gates on the 08:32 pull, so this table is short by design. Gap and price are the pre-market columns; the prior session's own move is in the sub-table underneath.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| CORT | 69.05 | 86.01 | +24.56 | 61.12-95.00 | n/a | prior close 69.05 | back to/below prior close 69.05 |
| ARTV | 3.93 | 4.69 | +19.34 | 4.05-4.90 | n/a | prior close 3.93 | back to/below prior close 3.93 |
| SFIX | 2.22 | 2.63 | +18.47 | 2.48-2.68 | n/a | prior close 2.22 | back to/below prior close 2.22 |
| MITK | 16.60 | 17.80 | +7.23 | 17.11-18.00 | n/a | prior close 16.60 | back to/below prior close 16.60 |
| QMCO | 15.71 | 16.71 | +6.37 | 15.44-16.90 | n/a | prior close 15.71 | back to/below prior close 15.71 |
| TRLV | 8.73 | 9.28 | +6.29 | 9.03-9.35 | n/a | prior close 8.73 | back to/below prior close 8.73 |
| RYAAY | 55.67 | 59.04 | +6.05 | 57.11-59.70 | n/a | prior close 55.67 | back to/below prior close 55.67 |
| LI | 10.65 | 11.29 | +5.96 | 11.05-11.29 | n/a | prior close 10.65 | back to/below prior close 10.65 |
| JBLU | 3.20 | 3.39 | +5.94 | 3.24-3.45 | n/a | prior close 3.20 | back to/below prior close 3.20 |
| AAL | 11.82 | 12.39 | +4.83 | 11.87-12.60 | n/a | prior close 11.82 | back to/below prior close 11.82 |
| UAL | 102.15 | 107.05 | +4.80 | 103.25-107.74 | n/a | prior close 102.15 | back to/below prior close 102.15 |
| APP | 438.37 | 459.38 | +4.79 | 430.66-460.55 | n/a | prior close 438.37 | back to/below prior close 438.37 |
| MICC | 19.66 | 20.53 | +4.43 | 20.51-21.37 | n/a | prior close 19.66 | back to/below prior close 19.66 |
| ALK | 35.06 | 36.60 | +4.38 | 35.81-37.06 | n/a | prior close 35.06 | back to/below prior close 35.06 |
| NET | 330.87 | 345.29 | +4.36 | 334.92-349.25 | n/a | prior close 330.87 | back to/below prior close 330.87 |
| ULCC | 8.05 | 8.40 | +4.35 | 8.08-8.50 | n/a | prior close 8.05 | back to/below prior close 8.05 |
| CIFR | 7.38 | 7.70 | +4.27 | 7.32-7.77 | n/a | prior close 7.38 | back to/below prior close 7.38 |
| ABNB | 184.07 | 191.85 | +4.23 | 187.65-191.85 | n/a | prior close 184.07 | back to/below prior close 184.07 |
| VNDA | 5.62 | 5.85 | +4.19 | 5.63-5.92 | n/a | $7.00 per share (Bausch Health cash proposal) | back to/below prior close 5.62 |
| BIDU | 61.57 | 64.10 | +4.11 | 63.05-64.10 | n/a | prior close 61.57 | back to/below prior close 61.57 |
| GFI | 37.31 | 38.84 | +4.10 | 38.42-39.10 | n/a | prior close 37.31 | back to/below prior close 37.31 |
| SERV | 1.97 | 2.05 | +4.06 | 1.92-2.19 | n/a | prior close 1.97 | back to/below prior close 1.97 |
| NIO | 2.48 | 2.58 | +4.06 | 2.54-2.59 | n/a | prior close 2.48 | back to/below prior close 2.48 |
| NCLH | 18.74 | 19.50 | +4.06 | 18.71-19.62 | n/a | prior close 18.74 | back to/below prior close 18.74 |
| DAL | 80.16 | 83.30 | +3.92 | 80.76-83.62 | n/a | prior close 80.16 | back to/below prior close 80.16 |

**Two names in the table carry no sourced catalyst.** **GFI +4.10%** is a gold miner on a $33.2bn cap with gold itself only +0.11% overnight, and **SERV +4.06%** (prior close 1.97, pre-market 2.05, $173.1m cap, 13.13% of ADV) has no driver in this run's sources.

### Thin tape

Gate A passed, Gate B failed. These names are real moves on real volume and their caps keep them out of the headline table. The four biggest prints on the screen sit here - **TRNR +110.06%** on a $580,081 market cap, **XTLB +49.18%** on $4.5m, **YSXT +45.51%** on $93.1m and **BRNX +38.32%** on $528,330 - and none of them carries a driver on file.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| TRNR | 0.3550 | 0.7457 | +110.06 | 0.3251-1.44 | n/a | prior close 0.3550 | back to/below prior close 0.3550 |
| XTLB | 1.22 | 1.82 | +49.18 | 1.33-2.13 | n/a | prior close 1.22 | back to/below prior close 1.22 |
| YSXT | 3.34 | 4.86 | +45.51 | 2.08-4.97 | n/a | prior close 3.34 | back to/below prior close 3.34 |
| BRNX | 0.5567 | 0.7700 | +38.32 | 0.5566-1.40 | n/a | prior close 0.5567 | back to/below prior close 0.5567 |
| NXAT | 0.2820 | 0.3605 | +27.85 | 0.2696-0.7400 | n/a | prior close 0.2820 | back to/below prior close 0.2820 |
| SLNH | 0.3165 | 0.3843 | +21.42 | 0.3092-0.4099 | n/a | prior close 0.3165 | back to/below prior close 0.3165 |
| AUID | 0.4390 | 0.4990 | +13.68 | 0.4300-0.5847 | n/a | prior close 0.4390 | back to/below prior close 0.4390 |
| RANI | 0.6230 | 0.6949 | +11.54 | 0.6301-0.6980 | n/a | prior close 0.6230 | back to/below prior close 0.6230 |
| MATH | 0.8900 | 0.9769 | +9.76 | 0.8500-1.10 | n/a | prior close 0.8900 | back to/below prior close 0.8900 |
| NXL | 1.74 | 1.90 | +9.20 | 1.73-2.04 | n/a | prior close 1.74 | back to/below prior close 1.74 |

### Yesterday's tape

The settled session of 2026-12-10, for context. These are the scanner's prior-session columns - close and change - not pre-market figures. A name can sit in the table above with a gap and here with the move that set it up.

| Ticker (prior session) | Close | Prior session % | Prior session $ move | Sector |
|---|---|---|---|---|
| CORT | 69.05 | -7.05 | -5.24 | Health Technology |
| ARTV | 3.93 | -1.01 | -0.04 | Health Technology |
| SFIX | 2.22 | -5.13 | -0.12 | Retail Trade |
| MITK | 16.60 | -11.75 | -2.21 | Technology Services |
| QMCO | 15.71 | +1.55 | 0.24 | Electronic Technology |
| TRLV | 8.73 | -8.59 | -0.82 | Process Industries |
| RYAAY | 55.67 | -1.78 | -1.01 | Transportation |
| LI | 10.65 | +1.43 | 0.15 | Consumer Durables |
| JBLU | 3.20 | -3.03 | -0.10 | Transportation |
| AAL | 11.82 | -2.31 | -0.28 | Transportation |
| UAL | 102.15 | -3.92 | -4.17 | Transportation |
| APP | 438.37 | +0.31 | 1.37 | Technology Services |
| MICC | 19.66 | -0.61 | -0.12 | Consumer Non-Durables |
| ALK | 35.06 | -1.96 | -0.70 | Transportation |
| NET | 330.87 | -5.36 | -18.73 | Technology Services |
| ULCC | 8.05 | -4.17 | -0.35 | Transportation |
| CIFR | 7.38 | -2.25 | -0.17 | Technology Services |
| ABNB | 184.07 | -2.91 | -5.51 | Consumer Services |
| VNDA | 5.62 | +31.50 | 1.35 | Health Technology |
| BIDU | 61.57 | -3.95 | -2.53 | Technology Services |
| GFI | 37.31 | -7.05 | -2.83 | Non-Energy Minerals |
| SERV | 1.97 | -9.01 | -0.20 | Producer Manufacturing |
| NIO | 2.48 | +7.36 | 0.17 | Consumer Durables |
| NCLH | 18.74 | -1.73 | -0.33 | Consumer Services |
| DAL | 80.16 | -2.41 | -1.98 | Transportation |

### Tail

The names the gates and the top-25 cap left out, ranked by absolute gap. Three cohorts, labelled: gate-fail means the name failed Gate A or Gate B; flat-print means it printed with a gap inside 3%; unranked means it cleared both gates and did not make the headline table. The flat-print cohort is a watchlist with one session of evidence behind it, not a ranking. This is a floor, not the whole cohort: the tail screen returned 400 rows against 2,506 names in its filter.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation | Cohort |
|---|---|---|---|---|---|---|---|---|
| AGXI | 34.00 | 25.67 | -24.49 | 18.60-30.55 | n/a | prior close 34.00 | below PM low 18.60 | gate-fail |
| ZCMD | 0.0507 | 0.0395 | -22.09 | 0.0381-0.0446 | n/a | prior close 0.0507 | below PM low 0.0381 | gate-fail |
| DRMA | 0.1540 | 0.1206 | -21.69 | 0.1137-0.3071 | n/a | prior close 0.1540 | below PM low 0.1137 | gate-fail |
| BGL | 0.0495 | 0.0390 | -21.21 | 0.0369-0.0477 | n/a | prior close 0.0495 | below PM low 0.0369 | gate-fail |
| LOBO | 1.10 | 0.8710 | -20.82 | 0.7711-0.9662 | n/a | prior close 1.10 | below PM low 0.7711 | gate-fail |
| YDKG | 0.6500 | 0.5200 | -20.00 | 0.4861-0.5684 | n/a | prior close 0.6500 | below PM low 0.4861 | gate-fail |
| YXT | 1.30 | 1.05 | -19.23 | 0.9745-1.20 | n/a | prior close 1.30 | below PM low 0.9745 | gate-fail |
| PLUT | 0.6401 | 0.5241 | -18.12 | 0.5241-0.5241 | n/a | prior close 0.6401 | below PM low 0.5241 | gate-fail |
| PTIV | 0.2416 | 0.1992 | -17.55 | 0.1610-0.3500 | n/a | prior close 0.2416 | below PM low 0.1610 | gate-fail |
| TOPP | 0.9200 | 0.7602 | -17.37 | 0.7386-0.7906 | n/a | prior close 0.9200 | below PM low 0.7386 | gate-fail |
| OPTU | 0.8068 | 0.6672 | -17.30 | 0.6542-0.6673 | n/a | prior close 0.8068 | below PM low 0.6542 | gate-fail |
| FOFO | 2.90 | 2.40 | -17.24 | 2.40-2.61 | n/a | prior close 2.90 | below PM low 2.40 | gate-fail |
| HBAN | 13.54 | 13.00 | -4.00 | 12.95-13.40 | n/a | prior close 13.54 | below PM low 12.95 | unranked |
| USAS | 1.94 | 2.02 | +3.90 | 2.00-2.08 | n/a | prior close 1.94 | back to/below prior close 1.94 | unranked |
| VOD | 14.25 | 14.80 | +3.86 | 14.76-14.89 | n/a | prior close 14.25 | back to/below prior close 14.25 | unranked |
| HCAC | 10.21 | 10.59 | +3.72 | 10.00-11.59 | n/a | prior close 10.21 | back to/below prior close 10.21 | unranked |
| TRX | 0.7705 | 0.7990 | +3.70 | 0.7599-0.8100 | n/a | prior close 0.7705 | back to/below prior close 0.7705 | unranked |
| CHWY | 25.78 | 24.85 | -3.61 | 24.19-24.96 | n/a | prior close 25.78 | below PM low 24.19 | unranked |
| BRAI | 1.25 | 1.21 | -3.58 | 1.21-1.24 | n/a | prior close 1.25 | below PM low 1.21 | unranked |
| CMBT | 19.17 | 18.49 | -3.55 | 18.46-18.69 | n/a | prior close 19.17 | below PM low 18.46 | unranked |
| RCL | 326.47 | 338.00 | +3.53 | 329.70-339.40 | n/a | prior close 326.47 | back to/below prior close 326.47 | unranked |
| DHT | 22.57 | 21.79 | -3.46 | 21.70-22.10 | n/a | prior close 22.57 | below PM low 21.70 | unranked |
| GT | 3.38 | 3.48 | +2.98 | 3.39-3.48 | n/a | prior close 3.38 | back to/below prior close 3.38 | flat-print |
| PAAS | 34.62 | 35.65 | +2.98 | 34.71-35.78 | n/a | prior close 34.62 | back to/below prior close 34.62 | flat-print |
| BILI | 12.35 | 12.71 | +2.91 | 12.47-12.71 | n/a | prior close 12.35 | back to/below prior close 12.35 | flat-print |
| BLDP | 1.06 | 1.09 | +2.83 | 1.06-1.09 | n/a | prior close 1.06 | back to/below prior close 1.06 | flat-print |
| MU | 709.77 | 729.71 | +2.81 | 697.55-736.99 | n/a | prior close 709.77 | back to/below prior close 709.77 | flat-print |
| GLXY | 9.97 | 10.25 | +2.81 | 9.80-10.38 | n/a | prior close 9.97 | back to/below prior close 9.97 | flat-print |
| IVA | 0.5558 | 0.5709 | +2.72 | 0.5000-0.5972 | n/a | prior close 0.5558 | back to/below prior close 0.5558 | flat-print |
| VST | 131.62 | 135.10 | +2.64 | 129.71-136.65 | n/a | prior close 131.62 | back to/below prior close 131.62 | flat-print |
| KGC | 18.98 | 19.48 | +2.63 | 19.22-19.75 | n/a | prior close 18.98 | back to/below prior close 18.98 | flat-print |
| BTDR | 3.42 | 3.51 | +2.63 | 3.35-3.65 | n/a | prior close 3.42 | back to/below prior close 3.42 | flat-print |
| GOOGL | 271.98 | 267.27 | -1.73 | 265.72-270.74 | n/a | prior close 271.98 | below PM low 265.72 | flat-print |
| MSFT | 441.60 | 439.50 | -0.48 | 435.80-442.18 | n/a | prior close 441.60 | below PM low 435.80 | flat-print |
| AMZN | 249.89 | 250.83 | +0.38 | 247.11-252.20 | n/a | prior close 249.89 | back to/below prior close 249.89 | flat-print |
| NVDA | 125.57 | 125.97 | +0.32 | 122.78-127.38 | n/a | prior close 125.57 | back to/below prior close 125.57 | flat-print |
| AAPL | 341.43 | 341.16 | -0.08 | 339.80-342.72 | n/a | prior close 341.43 | below PM low 339.80 | flat-print |

## 4. Top losers - top 10 market-wide

Same gates, from the loser screen. **PL -13.92%** is the guidance cut and its Gap:raise cell is the reason to read it, **GME -13.87%** is the 600 million share sale plan, **SSL -9.58%** and **NAT -6.95%** are the oil print, **RH -6.76%** is a lowered fiscal 2026 outlook, and **DELL -5.98%** is a $206.6bn cap with no driver in this run's sources.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| PL | 12.36 | 10.64 | -13.92 | 10.24-11.00 | 20.17x RE-RATING | prior close 12.36 | below PM low 10.24 |
| GME | 25.23 | 21.73 | -13.87 | 21.23-22.05 | n/a | prior close 25.23 | below PM low 21.23 |
| SSL | 11.79 | 10.66 | -9.58 | 10.49-10.75 | n/a | prior close 11.79 | below PM low 10.49 |
| NAT | 7.22 | 6.72 | -6.95 | 6.70-6.91 | n/a | prior close 7.22 | below PM low 6.70 |
| RH | 83.29 | 77.66 | -6.76 | 70.53-77.66 | n/a | prior close 83.29 | below PM low 70.53 |
| DELL | 329.99 | 310.25 | -5.98 | 300.11-318.75 | n/a | prior close 329.99 | below PM low 300.11 |
| KOS | 1.57 | 1.49 | -5.10 | 1.49-1.53 | n/a | prior close 1.57 | below PM low 1.49 |
| EQNR | 39.41 | 37.53 | -4.77 | 37.40-37.73 | n/a | prior close 39.41 | below PM low 37.40 |
| BP | 44.23 | 42.23 | -4.52 | 42.08-42.56 | n/a | prior close 44.23 | below PM low 42.08 |
| ATER | 1.78 | 1.70 | -4.49 | 1.68-1.73 | n/a | prior close 1.78 | below PM low 1.68 |

### Thin tape

Gate A passed, Gate B failed. The day's biggest collapse sits here: **FBLG -57.97%** on a $2.8m market cap, **NIVF -51.82%** on $92,027 and **JUNS -27.56%** on $1.6m - thin books and no driver.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| FBLG | 0.3118 | 0.1310 | -57.97 | 0.1289-0.5000 | n/a | prior close 0.3118 | below PM low 0.1289 |
| NIVF | 0.2968 | 0.1430 | -51.82 | 0.1346-0.2914 | n/a | prior close 0.2968 | below PM low 0.1346 |
| YFOR | 1.02 | 0.6300 | -38.24 | 0.6300-0.7665 | n/a | prior close 1.02 | below PM low 0.6300 |
| OBAI | 0.2380 | 0.1584 | -33.45 | 0.1491-0.4700 | n/a | prior close 0.2380 | below PM low 0.1491 |
| AZI | 0.2080 | 0.1488 | -28.46 | 0.1455-0.1865 | n/a | prior close 0.2080 | below PM low 0.1455 |
| JUNS | 1.20 | 0.8693 | -27.56 | 0.8250-0.9981 | n/a | prior close 1.20 | below PM low 0.8250 |
| HUBC | 0.3271 | 0.2400 | -26.63 | 0.2345-0.3192 | n/a | prior close 0.3271 | below PM low 0.2345 |
| RUBI | 0.0548 | 0.0411 | -25.00 | 0.0398-0.0610 | n/a | prior close 0.0548 | below PM low 0.0398 |

## 5. StockTwits lead read

The trending list from the StockTwits bridge at 08:32 ET. Each row is a price-check trigger, and the gap column is this pull's own number.

| Ticker | Trend score | Pre-market last | Gap % | Sector | Thesis |
|---|---|---|---|---|---|
| GOOGL | 14.71 | 267.27 | -1.73 | TechnologyServices | Alphabet shares are falling amid a broader tech selloff and rate concerns, with traders also debating whether AI search could weaken ad monetization and whether heavy AI spending will pay off. Many are frustrated by the stock's relative weakness and lack of a clear company-specific trig... |
| GOOG | 12.65 | 263.72 | -1.72 | TechnologyServices | Alphabet's selloff is fueling concerns that heavy AI infrastructure spending could weigh on cash flow while AI assistants threaten Search's advertising model and monetization. Bulls view the weakness as a buying opportunity, citing Gemini, Cloud and the company's broader business, while... |
| GME | 12.55 | 21.73 | -13.87 | RetailTrade | GameStop's filing for an at-the-market offering of up to 600 million shares, with proceeds potentially supporting its eBay acquisition effort, is the dominant topic. Many traders fear heavy dilution and pressure on existing shareholders, while others see the offering as funding flexibil... |
| VKTX | 12.26 | 39.15 | -3.07 | HealthTechnology | Unconfirmed AbbVie buyout or partnership speculation-fueled by reports of corporate jet visits to San Diego and AbbVie's interest in obesity-drug assets-is driving attention alongside VKTX's high-volume rally. Traders are split between expecting a strategic deal and viewing the move as... |
| META | 9.41 | 661.00 | +1.80 | TechnologyServices | Muse's expansion and growing feature set have fueled bullish interest, with traders pointing to adoption potential and analyst support; skeptics question whether the unproven AI agent can justify Meta's heavy AI spending. The enthusiasm is balanced by volatile trading and wider concerns... |
| UBER | 9.04 | 60.08 | -0.78 | Transportation | Analyst downgrades warning that Waymo and Tesla robotaxis could take rideshare share and pressure Uber's pricing have intensified selling and debate as the stock nears multiyear lows. Bears see a threat to Uber's marketplace model, while bulls argue its scale and partnerships with auton... |
| USO | 8.19 | 130.68 | -4.14 | Miscellaneous | Crude's sharp decline on hopes of reduced U.S.-Iran conflict risk-after a House war-powers vote and Israel's leadership change-is driving attention to USO, with expectations of weaker oil demand adding pressure. Traders are largely bearish and discussing further downside, though some wa... |
| TRLV | 7.54 | 9.28 | +6.29 | ProcessIndustries | Trulieve's expected Russell 2000/3000 inclusion and the potential for passive-fund buying are major topics, alongside regulatory changes traders see as favorable to licensed cannabis operators, including hemp restrictions and improved banking access. Many are bullish on those catalysts,... |
| RH | 7.24 | 77.66 | -6.76 | RetailTrade | RH's quarterly results missed expectations and its outlook was cut, with management citing higher mortgage rates and weakening housing demand for slower sales. Traders largely reacted bearishly and debated further downside amid concerns about demand and debt, while some saw the selloff... |
| PL | 7.03 | 10.64 | -13.92 | TechnologyServices | Planet Labs' quarterly results and record European defense contract drew attention, but a weaker-than-expected revenue outlook overshadowed the beat and sparked a sharp after-hours selloff. Traders are split between viewing the reaction as an overreaction to guidance and worrying about... |
| CIFR | 6.81 | 7.70 | +4.27 | TechnologyServices | no thesis published |
| LYFT | 6.19 | 14.90 | -2.10 | Transportation | no thesis published |
| APP | 5.75 | 459.38 | +4.79 | TechnologyServices | no thesis published |
| EBAY | 5.32 | 103.69 | +2.24 | RetailTrade | no thesis published |
| NUVB | 5.03 | 5.27 | -0.38 | HealthTechnology | no thesis published |

## 6. Watchlist

From refs/watchlist.yaml on the outputs repo, fetched at run time.

| Ticker | Prior close | Pre-market last | Gap % | Note |
|---|---|---|---|---|
| AAPL | 341.43 | 341.16 | -0.08 | mega-cap core |
| MSFT | 441.60 | 439.50 | -0.48 | mega-cap core |
| NVDA | 125.57 | 125.97 | +0.32 | AI hardware leg |
| GOOGL | 271.98 | 267.27 | -1.73 | trending number one on the platform |
| AMZN | 249.89 | 250.83 | +0.38 | mega-cap core |
| IWM | 264.13 | 264.12 | -0.01 | small-cap beta leg |
| GLD | 338.14 | 341.19 | +0.90 | gold leg |
| TLT | 81.55 | 81.48 | -0.09 | duration leg |

## 7. Overnight / futures / index / crypto

Front-month futures and the overnight cash markets, from the MCP bridge's market-recap. A futures print and a settled index close are different things, so every row carries its own stamp.

| Instrument | Level | Change % | as_of (ET) |
|---|---|---|---|
| S&P 500 future (Dec-26) | 7058.75 | +0.08 | 08:22 |
| Nasdaq 100 future (Dec-26) | 26102.25 | +0.34 | 08:22 |
| Dow future (Dec-26) | 49192.00 | +0.02 | 08:22 |
| Russell 2000 future (Dec-26) | 2655.80 | +0.03 | 08:22 |
| Nikkei 225 (Japan) | 57564.61 | -3.76 | 08:32 |
| Hang Seng (Hong Kong) | 22227.41 | -0.96 | 08:32 |
| Shanghai Composite (China) | 3629.10 | -0.16 | 08:32 |
| FTSE 100 (UK) | 10766.25 | -1.02 | 08:32 |
| DAX (Germany) | 25188.58 | -1.63 | 08:32 |
| S&P 500 | 7046.57 | -2.91 | 08:32 |
| US 10-Year Yield | 4.929 | +0.00 | 08:32 |
| US Dollar Index (DXY) | 105.22 | -0.42 | 08:32 |
| WTI Crude Oil | 77.940 | -4.85 | 08:32 |
| Gold | 3750.10 | +0.11 | 08:32 |
| Bitcoin | 46734.86 | -0.30 | 08:32 |

## 8. Macro calendar

- **No 08:30 ET US release is scheduled for today.** macro_actual.py returns not_yet_posted for both releases it tracks: the NY Fed's page still carries the 2026-11 Empire State survey and the BLS API's newest payroll observation is 2026-11, because neither is on the 11 December calendar.
- **10:00 ET** - University of Michigan preliminary consumer sentiment and inflation expectations; the previous print is 51.5 and no forecast is published.
- **14:00 ET** - FOMC member Waller speaks.
- **Next:** CPI on Monday 14 December, PPI and retail sales on Tuesday 15 December.
- Source: [macro calendar](https://usestriv.com/economic-calendar) and the macro_actual.py read against the NY Fed release page and the BLS public API. The 10-year yield is 4.929% and the Fed hiked 25bp on Wednesday, so the rate backdrop is the macro of the day.

## 9. Earnings today

**Cron #19's roster file for 2026-12-11 is absent** - earnings/2026-12-11-reminders.md returned 404 - so this roster is the pull's own earnings calendar cross-checked against one calendar aggregator. The aggregator lists six reporters before the open: DLAPQ (Delta Apparel), EDSA (Edesa Biotech), GENC (Gencor Industries), IMMR (Immersion), JOUT (Johnson Outdoors) and PFX (PhenixFIN).

**Still ahead (AMC)** - no name in the pull's calendar carries an after-market release time. No S&P 500 name reports today, so the tape carries no scheduled binary from an earnings calendar.

| Ticker | Company | Release | EPS est | Market cap |
|---|---|---|---|---|
| AAME | Atlantic American Corporation | time-not-supplied | n/a | $29,780,040 |
| AREC | American Resources Corporation | time-not-supplied | ($0.10) | $147,660,592 |
| AXR | AMREP Corporation | time-not-supplied | n/a | $106,230,736 |
| CELU | Celularity Inc. | time-not-supplied | n/a | $20,148,628 |
| EDSA | Edesa Biotech, Inc. | time-not-supplied | ($0.57) | $30,113,302 |
| ENLV | Enlivex Ltd. | time-not-supplied | n/a | $1,262,124 |
| JOUT | Johnson Outdoors Inc. | time-pre-market | ($0.79) | $465,192,544 |
| MSB | Mesabi Trust | time-not-supplied | n/a | $188,403,344 |
| PFX | PhenixFIN Corporation | time-not-supplied | $0.60 | $75,358,272 |
| PVL | Permianville Royalty Trust | time-not-supplied | n/a | $62,700,000 |
| SCLX | Scilex Holding Company | time-not-supplied | n/a | $10,616,250 |
| SIDU | Sidus Space, Inc. | time-not-supplied | n/a | $99,970,128 |
| TOUR | Tuniu Corporation | time-not-supplied | n/a | $40,630,452 |

Source: the pull's own earnings calendar, and [the 11 December calendar](https://askthedate.com/America/New_York/en/earnings-calendar/2026-12-11/).

## 10. Source health

- **The screen.** One pull at 08:32 ET: the +/-3% band is complete (227 gainers against a totalCount of 227, 282 decliners against a totalCount of 282), the tail screen is a floor (400 rows against 2,506 names in its filter), and the merged table carries 787 names with a pre-market print. Gate A and Gate B are computed from the reconciled market cap, not from the scanner's own field.
- **Cap reconciliation.** The sweep flagged 111 names for a disagreement of more than 15% between the scanner cap and an independent source, and 6 of them carry a cap_basis_mismatch - JZ, XTLB, FRSX, ADXN, PPBT and RADX - meaning the published cap was rebuilt on the median implied share count rather than taken from the scanner, because the stockanalysis share count sat more than 2x above every other source on an ordinary-share basis. Every published market cap and every gate decision uses the rebuilt figure.
- **One row failed the close reconciliation.** RBCAA's scanner close of 79.50 is stale by a session - the -6.47% the scanner carries is the 9 December move - and the bridge puts the 10 December close at 84.97. It also fails Gate A on a 421-share pre-market book, so it is not published in the tables or the companion CSV.
- **Five rows carry no published market cap** - GLD, IWM, TLT and USO are funds with no share count in the scanner, and AIOK's scanner cap is null. They are published with an empty cap and never with a zero, and they are left out of the tail tier because a market-cap gate cannot be applied to a fund.
- **Cron #19 (earnings reminder)** - degraded. earnings/2026-12-11-reminders.md returned 404 on both the contents API and the raw CDN, so the roster in section 9 is the pull's own earnings calendar plus one calendar aggregator instead.
- **Cron #15 (earnings reactions)** - ok. The 59 pre-market gap rows, the PRE_GAP tags and the catalyst text for SFIX, MITK, PL, RH and GME come from that file, and it is the cross-check on this brief's own screen.
- **macro_actual.py** - degraded for this fire. It returned not_yet_posted for the NY Empire State and the Employment Situation because neither release is on today's calendar, so section 8 publishes the calendar rather than a print. No macro value in this brief comes from a search result or from FRED.
- **The guidance-delta helper** - ok. tools/gap_fundamentals.py computes the v3 Gap:raise column. One name carries a delta: PL, whose fiscal 2027 revenue guide was narrowed from $430m-$441m in September to $430m-$435m on 10 December, a midpoint move of 435.5 to 432.5, or -0.69%, so a -13.92% gap is 20.17x the size of the change it prices and is published with a RE-RATING marker. Every other published name reads n/a rather than a ratio nobody can reproduce.
- **Web search** - ok. The catalysts come from Reuters, the WSJ, CNBC, Investing.com, Benzinga, Seeking Alpha, the BusinessWire release carried by stockanalysis.com, Bausch Health's investor relations page, RH's 8-K exhibit, and the earnings and macro calendars - each fetched on 2026-12-11.
- **Delivery.** The pull of record is the 08:32 ET pre-market snapshot and every number in this artifact is that snapshot. It was written before the open, so the levels are decision levels for a session that has not started.

## 11. Open research queue

1. **CORT's PDUFA extension.** The 17 March 2027 date is now the event and the December decision is off the calendar; watch whether the market's relief reading survives the session, and at what price.
2. **The oil elasticity.** The House vote still needs the Senate, so watch WTI against $80.00 for a rebuilt risk premium - the airline bid and the energy give-back both key off it.
3. **VNDA against the $7.00 bid.** The spread is the trade: at 5.85 the stock still sits under Bausch Health's cash proposal, and the board's answer to a non-binding offer is the event.
4. **GME's 600 million share plan.** The size of the sale against the float decides whether the -13.87% gap is an overhang or a one-off.
5. **Whether the airline bid survives the open.** No airline in the cluster is above 3.07% of ADV, so the whole group is marked on a quote rather than on a market.

