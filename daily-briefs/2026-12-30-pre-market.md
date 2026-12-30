---
date: 2026-12-30
cron: 26-agentic-pre-market-brief
contract: premarket-brief-artifact-v3
fire_time_et: 2026-12-30 08:30
snapshot_et: 08:32
source: TradingView america scanner + MCP-bridge market-recap
status: degraded
themes: 7
up_3pct: 222
down_3pct: 163
screen_complete: true
tail_tier: premarket-brief-tail-v1
tail_rows: 24
degraded_sources: 1
---

# Pre-market brief - Wednesday 30 December 2026

**DEGRADED 1 . US pre-market brief 2026-12-30 . cyber bid on thin books, FOMC minutes mid-session**

- **Day over day** - 9 of yesterday's published names are still on today's tape (CRML, DAIC, GPRO, IONQ, IVA, LZM, SGLY, SXTC, TAOP), 54 are new and 42 dropped off, including five of yesterday's setups (XRX, GEMI, USAR, LAES, RGTI).
- **The one number** - SHAZ **+11.47%**, the only gap on the tape priced against a hard dollar figure the company published this morning (a US$920m GPU contract).
- **The one deviation** - the macro reader returned an Empire State release dated 15 December, not today, so no macro actual is published; section 8 carries the day's schedule only.
- **The shape** - 222 names are at or above +3% and 163 are at or below -3%, both screens read in full; the gates cleared 28 gainers and 4 decliners, and the top 25 gainers are published below.
- **Full table** - 2026-12-30-pre-market.csv (692 rows, one per name that printed pre-market).

## Bottom line

1. **The one setup** - SHAZ **+11.47%** on a US$920m GPU contract - the trigger is a hold above the 30.51 prior close; invalidated by a trade back to/below prior close 30.51.
2. **The one risk** - the cyber bid carrying the tape - it rests on thin books (the median pre-market print across the 13 cyber stocks is 1.1% of the 30-day average volume) with the FOMC minutes landing mid-session; a break of OKTA below 242.50 breaks the bid.
3. **The one thing to watch** - SHAZ at 34.01 - a pre-market print back under 34.01 before 09:30 says the contract is being sold; a print above the 34.15 pre-market high says the gap is holding.

## Yesterday's brief - what happened

Reviewed the **2026-12-29** pre-market brief. "Yesterday's close" is the close of the last completed regular session (**2026-12-29**); "Today's move" is that session's % change vs its own prior close. "Thesis held?" is tested against the invalidation level the 2026-12-29 brief published, across every session from 2026-12-29 to 2026-12-29: **WORKED** = the invalidation held, the setup's trigger was reached and the session moved with it, **HELD** = the invalidation held and the session moved with the setup but the trigger could not be resolved, **SURVIVED** = the invalidation held but the trigger was never reached, so the setup never activated, **BROKE** = the level was traded through, **PARTIAL** = the level held but the session moved against it, **UNJUDGED** = no level or no price. Price cross-check: closes agree with the 2026-12-29 post-market brief.

| Name | Setup (yesterday) | Yesterday's close | Today's move | Thesis held? |
|---|---|---|---|---|
| XRX | Cluster C - The squeeze and meme tape keeps paying | 1.53 | -13.56% | BROKE (the 1.77 invalidation was traded through on 2026-12-29) |
| GPRO | Cluster C - The squeeze and meme tape keeps paying | 0.7790 | -13.06% | BROKE (the 0.8964 invalidation was traded through on 2026-12-29) |
| LZM | Cluster B - One nickel asset sale is the day's largest clean move | 3.88 | -8.49% | BROKE (the 4.24 invalidation was traded through on 2026-12-29) |
| USAR | Cluster B - One nickel asset sale is the day's largest clean move | 7.24 | +5.00% | HELD (the 6.75 invalidation held and the session moved with the setup) |
| IONQ | Cluster A - Quantum computing reprices on two dated catalysts | 32.05 | +8.39% | WORKED (the 29.57 invalidation held, the 31.72 pre-market-high break was reached on 2026-12-29, and the session moved with the setup) |
| CRML | Cluster B - One nickel asset sale is the day's largest clean move | 4.18 | +19.09% | WORKED (the 3.51 invalidation held, the 3.62 pre-market-high break was reached on 2026-12-29, and the session moved with the setup) |
| LAES | Cluster A - Quantum computing reprices on two dated catalysts | 2.07 | -5.48% | BROKE (the 2.19 invalidation was traded through on 2026-12-29) |
| RGTI | Cluster A - Quantum computing reprices on two dated catalysts | 10.56 | +3.23% | WORKED (the 10.23 invalidation held, the 10.7 pre-market-high break was reached on 2026-12-29, and the session moved with the setup) |
| XPEV | Cluster D - A fusion milestone and a China robotaxi launch | 9.31 | +2.65% | WORKED (the 9.07 invalidation held, the 9.42 pre-market-high break was reached on 2026-12-29, and the session moved with the setup) |
| RKLB | Cluster E - Space news that the book did not follow | 53.67 | -0.99% | BROKE (the 53.85 invalidation was traded through on 2026-12-29) |
| GEMI | Cluster C - The squeeze and meme tape keeps paying | 1.56 | +16.85% | WORKED (the 1.33 invalidation held, the 1.48 pre-market-high break was reached on 2026-12-29, and the session moved with the setup) |
| XNDU | Cluster A - Quantum computing reprices on two dated catalysts | 3.23 | -4.72% | BROKE (the 3.39 invalidation was traded through on 2026-12-29) |
| GFUZ | Cluster D - A fusion milestone and a China robotaxi launch | 5.45 | -0.55% | BROKE (the 5.48 invalidation was traded through on 2026-12-29) |
| FLY | Cluster E - Space news that the book did not follow | 18.98 | -1.17% | BROKE (the 19.2 invalidation was traded through on 2026-12-29) |

## 1. TL;DR

- **Cybersecurity - a second session of buying** after Alphabet disclosed that an attacker stole code from two of its Gemini models: **AKAM +4.98%**, **RPD +4.35%**, **NTSK +4.17%**, **OKTA +4.07%**, **S +3.59%**, **CRWD +3.48%**, **PANW +3.12%**, **ATEN +3.07%**, **FTNT +3.07%**, **RBRK +3.02%**, and the pure-play ETFs **BUG +3.65%**, **HACK +2.88%**, **CIBR +2.54%**.
- **AI compute contracts** - **SHAZ +11.47%** on a US$920m GPU contract for 10.6 MW over 4.75 years (US$18.2m per MW annually), announced at 07:00 ET alongside a US$330m oversubscribed financing anchored by Oaktree; the new and amended contracts take the contracted total above US$2.5bn.
- **China copper ADRs** - **JLHL +32.59%** with COMEX copper +1.39%, plus **TMQ +7.14%** and **CRML +5.98%**. No company announcement surfaced for JLHL, whose 29 December session traded 29,677 shares.
- **Digital-asset treasury** - **CYPH +10.43%** with Zcash +10.08% on the tape and bitcoin +1.14%.
- **Quantum** - **IONQ +3.19%** extends yesterday's S&P MidCap 400 inclusion after a session in which the stock closed +8.39% on 29 December.
- **BlackBerry** - **BB +5.33%** into the Nvidia CES showcase, after a year-to-date run that made it the TSX's top performer.
- **Single-name with no catalyst sourced in this run** - **IVA +21.21%** and **SOC +10.56%** move on no news this artifact can source; both are published with levels and no story.
- **Your watchlist is flat** - AAPL **-0.19%**, MSFT **+0.16%**, NVDA **+0.47%**, GOOGL **+0.23%**, AMZN **+0.38%**, IWM **+0.20%**, GLD **-0.46%**, TLT **-0.37%** - and not one of them sits in a theme below.
- **Post-open limit** - 71% of every session's 20%+ moves happen after 09:30, so this brief cannot name them; it names the tape you can trade into the open.

### Setup filter - the rule and today's near-misses

A candidate must clear six tests: a catalyst sourced for that name, a catalyst that is not a scheduled binary verdict, a gap that runs the way the long bets, a gap that holds (pre-market last within 1% of the pre-market high), a book of at least 5% of the 30-day average volume, and a published market cap of at least $100M.

**One name cleared all six: SHAZ.** The near-misses, and the test each one failed:

| Name | Pre-market last | Gap % | Test failed | %ADV | Pre-market volume |
|---|---|---|---|---|---|
| JLHL | 14.32 | +32.59% | catalyst, gap holds | 100.1 | 789,864 |
| IVA | 0.8196 | +21.21% | catalyst, gap holds | 7.0 | 809,267 |
| SOC | 0.7601 | +10.56% | catalyst, gap holds, book | 2.7 | 647,311 |
| CYPH | 17.72 | +10.43% | catalyst, gap holds, book | 4.6 | 74,259 |
| TMQ | 1.35 | +7.14% | catalyst, gap holds | 5.8 | 124,556 |
| CRML | 4.43 | +5.98% | catalyst | 16.1 | 3,063,495 |

## 2. Theme clusters

Every name below carries its levels: prior close, pre-market last, gap, pre-market range, key level and invalidation. The key level is the prior close (the gap-fill level) unless the catalyst published a price that decides the name, and the invalidation is always the downside level that kills the long.

### Cluster A - Cybersecurity: a second session of buying after Alphabet's Gemini code theft

Alphabet said an attacker stole code from two of its popular AI models from a standalone cloud testing environment hosting the Gemini models; the disclosure put the whole security complex in the bid for a second session after the group closed up on 29 December. The catalyst is one named event and it applies to every name in this cluster - it is not a per-name announcement, and this artifact sources no company-specific release for any of them. Wyoming declared a cyberattack emergency overnight and RS Group disclosed an incident affecting its international operations, which is why the European security names are down while the US ones are up.

The book's problem is the cluster's problem: the median pre-market print across the 13 cyber stocks is 1.1% of the 30-day average volume, and only RBRK clears 1% of its average. This is a bid on a thin tape.

Sources: CNBC, Stocks making the biggest moves premarket (30 Dec 2026, 08:01 ET) - cnbc.com/2026/12/30/stocks-moving-the-most-today-live-updates.html; Reuters, Wall St futures subdued as AI jitters persist; Fed minutes on tap (30 Dec 2026) - reuters.com/legal/government/wall-st-futures-subdued-ai-jitters-persist-fed-minutes-tap-2026-12-30/; Yahoo Finance, Ackman on a massive global cyber security problem (30 Dec 2026, 01:44 ET).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| AKAM | 122.00 | 128.07 | +4.98% | 123.00-128.11 | n/a | prior close 122.00 | back to/below prior close 122.00 |
| RSKD | 10.82 | 11.34 | +4.81% | 10.82-11.35 | n/a | prior close 10.82 | back to/below prior close 10.82 |
| RPD | 22.76 | 23.75 | +4.35% | 23.22-23.90 | n/a | prior close 22.76 | back to/below prior close 22.76 |
| NTSK | 41.49 | 43.22 | +4.17% | 42.03-43.42 | n/a | prior close 41.49 | back to/below prior close 41.49 |
| OKTA | 242.50 | 252.36 | +4.07% | 248.50-253.80 | n/a | prior close 242.50 | back to/below prior close 242.50 |
| S | 36.58 | 37.89 | +3.59% | 37.62-38.25 | n/a | prior close 36.58 | back to/below prior close 36.58 |
| CRWD | 263.13 | 272.30 | +3.48% | 270.67-274.40 | n/a | prior close 263.13 | back to/below prior close 263.13 |
| SAIL | 28.22 | 29.17 | +3.37% | 28.76-29.49 | n/a | prior close 28.22 | back to/below prior close 28.22 |
| TENB | 59.51 | 61.42 | +3.22% | 60.29-62.10 | n/a | prior close 59.51 | back to/below prior close 59.51 |
| PANW | 507.71 | 523.56 | +3.12% | 521.21-528.99 | n/a | prior close 507.71 | back to/below prior close 507.71 |
| ATEN | 47.29 | 48.74 | +3.07% | 48.28-48.99 | n/a | prior close 47.29 | back to/below prior close 47.29 |
| FTNT | 208.01 | 214.39 | +3.07% | 213.60-217.50 | n/a | prior close 208.01 | back to/below prior close 208.01 |
| RBRK | 149.42 | 153.94 | +3.02% | 153.46-157.00 | n/a | prior close 149.42 | back to/below prior close 149.42 |
| BUG | 62.95 | 65.25 | +3.65% | 64.40-66.15 | n/a | prior close 62.95 | back to/below prior close 62.95 |
| HACK | 156.25 | 160.75 | +2.88% | 160.01-161.78 | n/a | prior close 156.25 | back to/below prior close 156.25 |
| CIBR | 120.64 | 123.71 | +2.54% | 123.02-124.50 | n/a | prior close 120.64 | back to/below prior close 120.64 |

### Cluster B - AI compute contracts: Sharon AI's US$920m GPU deal

Sharon AI announced at 07:00 ET a US$920m GPU contract for 10.6 MW over 4.75 years - US$18.2m per MW annually - together with an oversubscribed US$330m strategic financing for the first 80 MW at the Albury Technology Park, anchored by Oaktree Capital Management, of which a US$230m prepayment is earmarked to pay down senior debt on the cluster. New and amended contracts take the contracted total above US$2.5bn. This is the only gap on today's tape that is priced against a hard dollar figure the company itself published this morning, and it is the one setup this brief publishes.

Sources: Morningstar / PR Newswire, Sharon AI Signs US$920 Million GPU Contract for 10.6 MW Over 4.75 Years (30 Dec 2026) and Sharon AI Announces Oversubscribed US$330 Million Strategic Financing (30 Dec 2026); Market Chameleon (30 Dec 2026, 08:05 ET).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| SHAZ | 30.51 | 34.01 | +11.47% | 30.40-34.15 | n/a | prior close 30.51 | back to/below prior close 30.51 |

### Cluster C - Copper and the China mining ADRs

COMEX copper is +1.39% at 5.51 and the China-listed copper and rare-earth ADRs are the tape's cleanest beta expression. JLHL is the outlier: **JLHL +32.59%** on a pre-market book of 789,864 shares, but no company announcement surfaced this morning and the 29 December session traded 29,677 shares - this is momentum in a thin float, not a catalyst. LZM is the same cluster on the other side of the tape: **LZM -3.09%** after the US$831m sale of its Kabanga nickel stake to China's Lygend (announced 28-29 December), which is a deal that is done, and the market is taking the profit.

Sources: Kitco / Reuters, Lifezone to exit Tanzania nickel project in $831 million sale to China's Lygend (29 Dec 2026, 16:54 ET); Morningstar / PR Newswire, Lifezone Metals Announces Exclusive Memorandum of Agreement with Lygend; Tickeron and Longbridge on JLHL's thin float and repeated volatility halts.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| JLHL | 10.80 | 14.32 | +32.59% | 10.77-16.40 | n/a | prior close 10.80 | back to/below prior close 10.80 |
| TMQ | 1.26 | 1.35 | +7.14% | 1.30-1.40 | n/a | prior close 1.26 | back to/below prior close 1.26 |
| CRML | 4.18 | 4.43 | +5.98% | 4.18-4.46 | n/a | prior close 4.18 | back to/below prior close 4.18 |
| LZM | 3.88 | 3.76 | -3.09% | 3.74-3.86 | n/a | prior close 3.88 | below PM low 3.74 |

### Cluster D - Quantum: the S&P MidCap 400 inclusion keeps paying

S&P Dow Jones Indices said IonQ will join the S&P MidCap 400, and the passive bid has not finished: the stock closed **IONQ +8.39%** on 29 December and is **IONQ +3.19%** pre-market today. The index event is dated 29 December, so this is a continuation, not a new catalyst.

Sources: Motley Fool, Stock Market Today, Dec. 29: IonQ Jumps on S&P MidCap 400 Inclusion (29 Dec 2026); GuruFocus/Investing.com (30 Dec 2026, 07:22 ET).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| IONQ | 32.05 | 33.07 | +3.19% | 32.20-33.64 | n/a | prior close 32.05 | back to/below prior close 32.05 |

### Cluster E - Digital-asset treasury

Zcash is +10.08% and bitcoin +1.14%, and Cypherpunk - the Zcash digital-asset treasury - is **CYPH +10.43%** after a **CYPH +16.90%** session on 29 December. The driver is the coin, not a company event: this artifact sources no company-specific catalyst for the name, so it is published as sector beta with levels and no story.

Sources: MCP-bridge market-recap quotes for ZEC-USD and BTC-USD (30 Dec 2026, 08:35 ET); Robinhood company profile (CYPH manages a digital asset treasury strategy focused on Zcash).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| CYPH | 16.05 | 17.72 | +10.43% | 16.78-18.20 | n/a | prior close 16.05 | back to/below prior close 16.05 |

### Cluster F - BlackBerry: QNX and the Nvidia CES showcase

BlackBerry is **BB +5.33%** on the run into the Nvidia CES showcase, after a 261% year-to-date gain that made it the top performer on the TSX. The QNX physical-AI and robotics demonstrations are the story the tape is trading; the StockTwits thesis is explicit that no new customer win or partnership has been established, so this is a narrative catalyst, not a hard number, and the book is thin at 3.6% of the 30-day average volume.

Sources: Yahoo Finance, BlackBerry Eyes Canada's Stock Market Crown After 2026 Wall Street Rally - Retail Bets On Nvidia-Powered AI At CES (30 Dec 2026, 01:06 ET); CanadaQuant (30 Dec 2026); StockTwits trending summary (30 Dec 2026, 08:28 ET).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| BB | 12.95 | 13.64 | +5.33% | 13.08-13.72 | n/a | prior close 12.95 | back to/below prior close 12.95 |

### Cluster G - Single-name idiosyncratic: no catalyst sourced in this run

Inventiva is **IVA +21.21%** - the second-largest gap on the tape - and Sable Offshore is **SOC +10.56%**. This artifact sources no fresh catalyst for either name this morning. Inventiva rose 8.64% in the 29 December session on no event this brief can source, and Sable Offshore's last sourced event is the US$101.9m private placement and US$91m debt-relief package it closed on 21-23 December. Both are published with levels and no story; a name with a move and no explanation is still a move.

Sources: Perplexity Finance and Barchart quote pages for IVA (29 Dec 2026 close); Yahoo Finance / Globe and Mail press releases for SOC (21-23 Dec 2026) and Benzinga quote page (29 Dec 2026, 02:53 ET).

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| IVA | 0.6762 | 0.8196 | +21.21% | 0.6907-0.8309 | n/a | prior close 0.6762 | back to/below prior close 0.6762 |
| SOC | 0.6875 | 0.7601 | +10.56% | 0.7106-0.7964 | n/a | prior close 0.6875 | back to/below prior close 0.6875 |

## 3. Pre-market gaps - top 25 market-wide

The whole US market, screens read once at 08:32 ET. The band was read in full: 222 names at or above +3% and 163 at or below -3%, and the scanner returned every row on both screens, so the counts are exact and not floors. Gate A is liquidity (pre-market volume of at least 100,000 shares, or a $200M cap with 10,000 pre-market shares); Gate B is a $100M reconciled market cap, and the caps here are reconciled against Nasdaq, shibui and a direct share count, not the scanner's own figure.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| JLHL | 10.80 | 14.32 | +32.59% | 10.77-16.40 | n/a | prior close 10.80 | back to/below prior close 10.80 |
| IVA | 0.6762 | 0.8196 | +21.21% | 0.6907-0.8309 | n/a | prior close 0.6762 | back to/below prior close 0.6762 |
| SHAZ | 30.51 | 34.01 | +11.47% | 30.40-34.15 | n/a | prior close 30.51 | back to/below prior close 30.51 |
| SOC | 0.6875 | 0.7601 | +10.56% | 0.7106-0.7964 | n/a | prior close 0.6875 | back to/below prior close 0.6875 |
| CYPH | 16.05 | 17.72 | +10.43% | 16.78-18.20 | n/a | prior close 16.05 | back to/below prior close 16.05 |
| TMQ | 1.26 | 1.35 | +7.14% | 1.30-1.40 | n/a | prior close 1.26 | back to/below prior close 1.26 |
| CRML | 4.18 | 4.43 | +5.98% | 4.18-4.46 | n/a | prior close 4.18 | back to/below prior close 4.18 |
| BB | 12.95 | 13.64 | +5.33% | 13.08-13.72 | n/a | prior close 12.95 | back to/below prior close 12.95 |
| AKAM | 122.00 | 128.07 | +4.98% | 123.00-128.11 | n/a | prior close 122.00 | back to/below prior close 122.00 |
| RSKD | 10.82 | 11.34 | +4.81% | 10.82-11.35 | n/a | prior close 10.82 | back to/below prior close 10.82 |
| RPD | 22.76 | 23.75 | +4.35% | 23.22-23.90 | n/a | prior close 22.76 | back to/below prior close 22.76 |
| GCTS | 1.30 | 1.35 | +4.22% | 1.33-1.41 | n/a | prior close 1.30 | back to/below prior close 1.30 |
| NTSK | 41.49 | 43.22 | +4.17% | 42.03-43.42 | n/a | prior close 41.49 | back to/below prior close 41.49 |
| OKTA | 242.50 | 252.36 | +4.07% | 248.50-253.80 | n/a | prior close 242.50 | back to/below prior close 242.50 |
| S | 36.58 | 37.89 | +3.59% | 37.62-38.25 | n/a | prior close 36.58 | back to/below prior close 36.58 |
| BILI | 11.64 | 12.05 | +3.52% | 11.99-12.05 | n/a | prior close 11.64 | back to/below prior close 11.64 |
| CRWD | 263.13 | 272.30 | +3.48% | 270.67-274.40 | n/a | prior close 263.13 | back to/below prior close 263.13 |
| NRG | 107.61 | 111.25 | +3.38% | 108.77-111.99 | n/a | prior close 107.61 | back to/below prior close 107.61 |
| SAIL | 28.22 | 29.17 | +3.37% | 28.76-29.49 | n/a | prior close 28.22 | back to/below prior close 28.22 |
| TENB | 59.51 | 61.42 | +3.22% | 60.29-62.10 | n/a | prior close 59.51 | back to/below prior close 59.51 |
| IONQ | 32.05 | 33.07 | +3.19% | 32.20-33.64 | n/a | prior close 32.05 | back to/below prior close 32.05 |
| GPRO | 0.7792 | 0.8037 | +3.14% | 0.7568-0.8209 | n/a | prior close 0.7792 | back to/below prior close 0.7792 |
| PANW | 507.71 | 523.56 | +3.12% | 521.21-528.99 | n/a | prior close 507.71 | back to/below prior close 507.71 |
| ATEN | 47.29 | 48.74 | +3.07% | 48.28-48.99 | n/a | prior close 47.29 | back to/below prior close 47.29 |
| FTNT | 208.01 | 214.39 | +3.07% | 213.60-217.50 | n/a | prior close 208.01 | back to/below prior close 208.01 |

### Thin tape - Gate A only

These cleared liquidity and failed the $100M quality floor. The caps are reconciled, so they are genuinely sub-$10M companies - and the %ADV column is a mirage when the average is tiny: **AKAN +65.90%** is the widest print on the tape at 19,905,220 pre-market shares on a 2.3M cap. The six widest are below; the rest of this cohort sits in the tail tier.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| AKAN | 0.8800 | 1.46 | +65.90% | 0.9154-1.52 | n/a | prior close 0.8800 | back to/below prior close 0.8800 |
| SNSC | 0.1911 | 0.2695 | +41.03% | 0.1940-0.3475 | n/a | prior close 0.1911 | back to/below prior close 0.1911 |
| SGLY | 6.21 | 8.55 | +37.68% | 7.21-9.72 | n/a | prior close 6.21 | back to/below prior close 6.21 |
| OMSW | 0.0331 | 0.0414 | +25.08% | 0.0336-0.0569 | n/a | prior close 0.0331 | back to/below prior close 0.0331 |
| OXBR | 0.5310 | 0.6491 | +22.24% | 0.5576-0.6989 | n/a | prior close 0.5310 | back to/below prior close 0.5310 |
| OLOX | 0.1295 | 0.1530 | +18.15% | 0.1301-0.1881 | n/a | prior close 0.1295 | back to/below prior close 0.1295 |

### Yesterday's tape - the 29 December session

The prior session's own move, next to today's pre-market levels, for context on what the gap is being priced against. The last column is the 29 December session's change against its own prior close.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation | Prior session % |
|---|---|---|---|---|---|---|---|---|
| CRML | 4.18 | 4.43 | +5.98% | 4.18-4.46 | n/a | prior close 4.18 | back to/below prior close 4.18 | +19.09% |
| CYPH | 16.05 | 17.72 | +10.43% | 16.78-18.20 | n/a | prior close 16.05 | back to/below prior close 16.05 | +16.90% |
| GPRO | 0.7792 | 0.8037 | +3.14% | 0.7568-0.8209 | n/a | prior close 0.7792 | back to/below prior close 0.7792 | -13.07% |
| IVA | 0.6762 | 0.8196 | +21.21% | 0.6907-0.8309 | n/a | prior close 0.6762 | back to/below prior close 0.6762 | +8.64% |
| IONQ | 32.05 | 33.07 | +3.19% | 32.20-33.64 | n/a | prior close 32.05 | back to/below prior close 32.05 | +8.39% |
| SOC | 0.6875 | 0.7601 | +10.56% | 0.7106-0.7964 | n/a | prior close 0.6875 | back to/below prior close 0.6875 | +6.69% |
| GCTS | 1.30 | 1.35 | +4.22% | 1.33-1.41 | n/a | prior close 1.30 | back to/below prior close 1.30 | +6.56% |
| RPD | 22.76 | 23.75 | +4.35% | 23.22-23.90 | n/a | prior close 22.76 | back to/below prior close 22.76 | +5.71% |
| BILI | 11.64 | 12.05 | +3.52% | 11.99-12.05 | n/a | prior close 11.64 | back to/below prior close 11.64 | -5.37% |
| S | 36.58 | 37.89 | +3.59% | 37.62-38.25 | n/a | prior close 36.58 | back to/below prior close 36.58 | +5.02% |

### Tail

The names the gates and the top-25 cut left out. This is a candidate pool, not a ranking: the cohort label says why a row is here - gate-fail (it failed Gate A or Gate B and is published anyway), unranked (it passed both gates but did not make the top-25 table), flat-print (it printed with a gap inside 3%). The table is ranked by the size of the gap in either direction, so a name that gapped down and then ran is not filed under the losers. The tail screen returned 400 of 2,318 names, so this cohort is a floor, not the whole tail - the widest prints on the tape sit in the thin-tape block above and in the rows below.

| Ticker | Cohort | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|---|
| LNKS | gate-fail | 1.02 | 0.6200 | -39.22% | 0.6000-0.6645 | n/a | prior close 1.02 | below PM low 0.6000 |
| RFL | gate-fail | 1.58 | 1.12 | -29.17% | 1.03-1.62 | n/a | prior close 1.58 | below PM low 1.03 |
| DAIC | gate-fail | 0.1640 | 0.1261 | -23.11% | 0.1229-0.1384 | n/a | prior close 0.1640 | below PM low 0.1229 |
| NEXR | gate-fail | 0.6481 | 0.5101 | -21.29% | 0.4822-0.5293 | n/a | prior close 0.6481 | below PM low 0.4822 |
| TAOP | gate-fail | 0.2804 | 0.2210 | -21.18% | 0.2202-0.2579 | n/a | prior close 0.2804 | below PM low 0.2202 |
| WXM | gate-fail | 0.8520 | 0.6730 | -21.01% | 0.6010-1.26 | n/a | prior close 0.8520 | below PM low 0.6010 |
| SXTC | gate-fail | 0.8068 | 0.6480 | -19.68% | 0.6128-0.7848 | n/a | prior close 0.8068 | below PM low 0.6128 |
| GMEX | gate-fail | 0.4150 | 0.4884 | +17.69% | 0.4550-0.6994 | n/a | prior close 0.4150 | back to/below prior close 0.4150 |
| JOB | gate-fail | 7.75 | 6.42 | -17.14% | 6.42-6.42 | n/a | prior close 7.75 | below PM low 6.42 |
| APWC | gate-fail | 0.9502 | 1.11 | +16.82% | 1.10-1.33 | n/a | prior close 0.9502 | back to/below prior close 0.9502 |
| PLAY | unranked | 9.95 | 10.25 | +3.02% | 9.90-10.29 | n/a | prior close 9.95 | back to/below prior close 9.95 |
| FSLY | unranked | 20.31 | 20.92 | +3.00% | 20.62-20.92 | n/a | prior close 20.31 | back to/below prior close 20.31 |
| CJMB | flat-print | 0.1966 | 0.1908 | -2.95% | 0.1900-0.1980 | n/a | prior close 0.1966 | below PM low 0.1900 |
| BMNR | unranked | 12.75 | 13.10 | +2.75% | 13.01-13.23 | n/a | prior close 12.75 | back to/below prior close 12.75 |
| NET | unranked | 397.54 | 408.40 | +2.73% | 404.99-411.00 | n/a | prior close 397.54 | back to/below prior close 397.54 |
| DGXX | flat-print | 1.86 | 1.91 | +2.69% | 1.86-1.93 | n/a | prior close 1.86 | back to/below prior close 1.86 |
| HAIN | flat-print | 0.0790 | 0.0769 | -2.66% | 0.0729-0.0803 | n/a | prior close 0.0790 | below PM low 0.0729 |
| WFF | flat-print | 0.4745 | 0.4621 | -2.61% | 0.4600-0.4848 | n/a | prior close 0.4745 | below PM low 0.4600 |
| IHRT | flat-print | 0.4390 | 0.4499 | +2.48% | 0.3914-0.4903 | n/a | prior close 0.4390 | back to/below prior close 0.4390 |
| YRD | flat-print | 0.4110 | 0.4211 | +2.46% | 0.3917-0.4589 | n/a | prior close 0.4110 | back to/below prior close 0.4110 |
| SRFM | flat-print | 0.3651 | 0.3740 | +2.44% | 0.3623-0.3835 | n/a | prior close 0.3651 | back to/below prior close 0.3651 |
| QXL | flat-print | 3.70 | 3.79 | +2.43% | 3.65-4.10 | n/a | prior close 3.70 | back to/below prior close 3.70 |
| MVST | flat-print | 0.2607 | 0.2670 | +2.42% | 0.2550-0.2690 | n/a | prior close 0.2607 | back to/below prior close 0.2607 |
| SDEV | flat-print | 0.5277 | 0.5400 | +2.33% | 0.5326-0.5600 | n/a | prior close 0.5277 | back to/below prior close 0.5277 |

## 4. Top losers - market-wide

Only 4 names cleared both gates on the downside, so the loss side of the tape is narrow in quality terms - the wide decliners are in the tail tier, where **LNKS -39.22%** on a 1.8M reconciled cap and **RFL -29.17%** sit.

| Ticker | Prior close | Pre-market last | Gap % | PM range | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| GOTU | 1.92 | 1.85 | -3.60% | 1.85-1.90 | n/a | prior close 1.92 | below PM low 1.85 |
| NOG | 21.17 | 20.45 | -3.40% | 20.44-20.51 | n/a | prior close 21.17 | below PM low 20.44 |
| LU | 7.23 | 7.00 | -3.18% | 6.96-7.10 | n/a | prior close 7.23 | below PM low 6.96 |
| LZM | 3.88 | 3.76 | -3.09% | 3.74-3.86 | n/a | prior close 3.88 | below PM low 3.74 |

## 5. StockTwits lead read

The trending list, each row priced. The thesis text is truncated to 300 characters; the full text carries a social reading, not a catalyst, and the prices come from the same screen pull as the tables above.

| # | Ticker | Company | Pre-market gap | Trending thesis |
|---|---|---|---|---|
| 1 | BB | BlackBerry Ltd | +5.33% | BlackBerry's CES 2027 QNX demonstrations of Physical AI and robotics are drawing attention, with traders speculating about potential Alloy Kore customer wins or other partnership announcements; no new deal is established in the discussion. Many are bullish on QNX's growth prospects, while others poi |
| 2 | ANT | Anthropic | +2.09% | Discussion centers on Anthropic's reported undisclosed Claude app device-scanning test, which traders see as a privacy and trust risk with possible reputational or legal fallout. Bears also point to valuation, competition and upcoming share unlocks, while bulls argue the pullback is a buying opportu |
| 3 | USAR | USA Rare Earth Inc | +0.55% | USAR is drawing attention as traders bet that China may restrict rare-earth exports in response to U.S. chip controls, lifting rare-earth shares and fueling momentum and short-squeeze speculation. The possible curbs remain unconfirmed, and some traders warn the rally may fade, citing profit-taking,  |
| 4 | JLHL | Julong Holding Ltd. - Ordinary Shares - Class A | +32.59% | JLHL is drawing attention as a volatile, low-float Chinese small-cap momentum play, with traders pointing to concentrated insider ownership and borrowing costs as reasons a squeeze could amplify moves; others warn the run appears largely technical and flag dilution and pump-and-dump risk. No confirm |
| 5 | SKHY | SK Hynix Inc - ADR | +1.43% | SK Hynix is falling with memory peers as traders weigh China-competition concerns and fears that rising supply could signal a peak in the memory cycle. Bulls cite early HBM4E production and continued AI demand, but the conversation is dominated by whether those tailwinds can outweigh oversupply risk |
| 6 | SHAZ | SharonAI Holdings Inc. - Ordinary Shares - Class A | +11.47% | A new multi-year GPU-computing contract and financing for Sharon AI's Australian data-center buildout are drawing attention, with traders welcoming the customer prepayment and added funding as signs of execution. Some remain cautious because export-rule-related contract terminations reduced the back |
| 7 | BUG | Global X Funds - Global X Cybersecurity ETF | +3.65% | BUG is drawing attention as cybersecurity ETFs and stocks rally to new highs, with traders citing AI-enabled cyber threats and expectations for sustained security spending as sector tailwinds. Bulls view the move as continued momentum in a structural theme, while skeptics warn the ETF looks crowded  |
| 8 | SKYD | Skydance Corp. - Ordinary Shares - Class B | +1.22% | HBO's new Harry Potter series is drawing attention after reports of record streaming viewership and sign-ups, with bullish traders arguing the response could boost Skydance's streaming business. Others question whether the early audience will stick around or materially improve the company's finances |
| 9 | HACK | Amplify Cybersecurity ETF | +2.88% | HACK is drawing attention amid a strong cybersecurity-sector rally, as traders connect AI-enabled cyber threats and ongoing attacks with potentially rising demand for security spending. Many are bullish on the sector's momentum, while others warn the ETF looks extended and could face a pullback. |
| 10 | TAO.X | Bittensor | not a US equity | priced off the screen - A reported Bittensor security breach, involving compromised TAO and halted block production, is dominating discussion as traders question the network's security and confidence in the project. Some remain bullish on its decentralized-AI potential, but others are cautious pending a clear explanation a |
| 11 | PLTR | Palantir Technologies Inc | +0.68% | Palantir's rally toward its prior highs has traders focused on whether it can break through resistance, with bullish posts pointing to AI-driven growth and expanding commercial adoption. Skeptics counter that the valuation is stretched and highlight Michael Burry's reported short position and the ri |
| 12 | XAUUSD | Gold U.S. Dollar | not a US equity | priced off the screen - no thesis text |
| 13 | STRL | Sterling Construction Company, Inc. | +0.87% | no thesis text |
| 14 | ZEC.X | Zcash | not a US equity | priced off the screen - Zcash's rally is drawing attention amid discussion of quantum-resistant upgrades, including developers' plans for Hinoki and earlier Anthropic research exploring post-quantum protections. Traders are bullish on the security narrative and momentum, while others question whether the surge is driven by |
| 15 | CIBR | First Trust Exchange-Traded Fund III - First Trust NASDAQ Cybersecurity ETF | +2.54% | no thesis text |

## 6. Watchlist

The published watchlist (refs/watchlist.yaml on the outputs repo), pre-market against the last completed regular session. Not one of these names sits in a theme today, and none of them has a pre-market move worth a level.

| Ticker | Prior close | Pre-market last | Gap % |
|---|---|---|---|
| AAPL | 343.40 | 342.76 | -0.19% |
| MSFT | 461.84 | 462.58 | +0.16% |
| NVDA | 140.11 | 140.77 | +0.47% |
| GOOGL | 285.55 | 286.21 | +0.23% |
| AMZN | 273.99 | 275.04 | +0.38% |
| IWM | 266.58 | 267.11 | +0.20% |
| GLD | 324.24 | 322.75 | -0.46% |
| TLT | 79.45 | 79.16 | -0.37% |

## 7. Overnight - futures, index, crypto, rates

Quotes from the MCP bridge's market-recap. The futures prints are live (as_of 08:22-08:25 ET); the index and ETF lines are the last completed regular session's close (as_of 29 December 16:00 ET).

| Instrument | Last | Prev close | Change | As of (ET) |
|---|---|---|---|---|
| ES=F (S&P 500 futures) | 7,465.75 | 7,455.00 | +0.14% | 30 Dec 08:22 |
| NQ=F (Nasdaq 100 futures) | 28,167.25 | 28,020.75 | +0.52% | 30 Dec 08:22 |
| YM=F (Dow futures) | 50,827.00 | 50,812.00 | +0.03% | 30 Dec 08:22 |
| RTY=F (Russell 2000 futures) | 2,708.80 | 2,704.90 | +0.14% | 30 Dec 08:22 |
| SPY | 736.27 | 738.58 | -0.31% | 29 Dec 16:00 |
| QQQ | 674.72 | 678.67 | -0.58% | 29 Dec 16:00 |
| SMH (semis) | 444.03 | 451.71 | -1.70% | 29 Dec 16:00 |
| IWM | 266.58 | 267.21 | -0.24% | 29 Dec 16:00 |
| GLD | 324.24 | 329.02 | -1.45% | 29 Dec 16:00 |
| TLT | 79.45 | 79.67 | -0.28% | 29 Dec 16:00 |
| WTI crude (CL=F) | 77.00 | 78.93 | -2.45% | 30 Dec 08:22 |
| Gold (GC=F) | 3,534.10 | 3,564.20 | -0.84% | 30 Dec 08:22 |
| COMEX copper (HG=F) | 5.5110 | 5.4355 | +1.39% | 30 Dec 08:25 |
| 10-year Treasury yield | 5.064% | 5.064% | unchanged | 30 Dec 08:22 |
| Dollar index (DXY) | 106.98 | 106.81 | +0.16% | 30 Dec 08:25 |
| VIX | 15.52 | 15.55 | -0.19% | 30 Dec 08:20 |
| Bitcoin | 48,581.85 | 48,033.72 | +1.14% | 30 Dec 08:32 |
| Ether | 1,573.58 | 1,536.27 | +2.43% | 30 Dec 08:32 |
| Zcash | 952.15 | 864.95 | +10.08% | 30 Dec 08:35 |

## 8. Macro calendar

- 10:30 ET - EIA weekly petroleum status report; crude futures are -2.45% into it.
- Mid-session - FOMC minutes from the 8-9 December meeting, the day's headline risk (standard 14:00 ET release).
- The committee raised the target range 25bp to 4.00-4.25% unanimously; CME FedWatch prices an 85% chance of another 25bp hike in January (Reuters, 30 Dec 2026).
- Chicago business barometer (Chicago PMI) is also scheduled today; no consensus was published in the sources read.
- No macro actual is published: the Empire State reader returned a December release dated 15 December, so the figure it served is not a print of this day.

## 9. Earnings today

No reporter is in scope. Cron #19's 06:00 ET roster (earnings/2026-12-30-reminders.md) carries no S&P 500 constituent and no US-listed name at or above its $50B market-cap floor, and three independent calendars agree the day is a holiday-week tail. The day's calendar names are micro-caps, the largest of which is CHRN at $1.14B:

| Ticker | Company | Market cap | EPS est |
|---|---|---|---|
| TAYD | Taylor Devices, Inc. | $189,593,072 | $0.88 |
| CAAS | China Automotive Systems, Inc. | $126,415,240 | n/a |
| UCFI | CN Healthy Food Tech Group Corp. | $287,814,752 | n/a |
| NRT | North European Oil Royality Trust | $56,338,316 | n/a |
| JOB | GEE Group Inc. | $27,614,164 | n/a |
| RCON | Recon Technology, Ltd. | $22,528,876 | n/a |
| SJ | Scienjoy Holding Corporation | $39,392,712 | n/a |
| AACG | ATA Creativity Global | $38,682,172 | n/a |

Cron #19's roster itself is degraded on three source paths (Yahoo's earnings day page, the Nasdaq earnings calendar API and Yahoo's quote API); each was replaced by a working equivalent, and no published number is missing.

## 10. Source health

| Source | Status | Note |
|---|---|---|
| TradingView america scanner | ok | The screen of record. Band read at 08:32 ET: 222 gainers and 163 decliners, both screens returned every row (screen_complete: true). Zero violations of the close/change_abs identity and zero close-versus-pre-market reconcile mismatches on the 697 merged names. |
| Market-cap reconciliation | ok | 83 names had a cap disagreement over 15% and were rebuilt: Nasdaq /summary resolved 685 of 691, shibui 78 of 83, stockanalysis 62 of 83. The published cap is shares x close from the corroborated source; 10 names carry a basis mismatch and are named in the CSV's cap_source field. |
| MCP bridge market-recap | ok | Quotes, futures, crypto, FX and rates. Every ETF quote agreed with CNBC inside the same response. |
| StockTwits trending | ok | 15 names, each priced against the screen pull; the two crypto symbols and the gold pair are not US equities and are not priced. |
| Cron #19 earnings roster | ok | Fetched (earnings/2026-12-30-reminders.md); its own three degraded source paths are disclosed in that artifact and do not affect this brief. |
| Cron #15 earnings reactions | ok | Fetched (earnings/2026-12-30-reactions.md); its JLHL PRE_GAP row (+36.11%) agrees with this screen's direction. |
| Cron #10 breadth snapshot | ok | Fetched (daily-screens/2026-12-29/breadth-snapshot.md); it describes the 2026-12-28 settled session: 65.25% of 892 large caps above their 20-DMA, the 86.2 percentile, divergence -14.75pp. |
| Watchlist file | ok | refs/watchlist.yaml fetched; eight names, all published in section 6. |
| macro_actual.py (NY Empire reader) | degraded | The reader anchored on the release MONTH and served a December print dated 15 December rather than a print of 30 December (verified against the NY Fed release calendar). No macro actual is published; the defect is disclosed rather than a number that is not of the day. |
| Tail screen | floor | The tail screen returned 400 of 2,318 names by its own range; the tail tier is a floor, not the whole cohort. The +/-3% band, which carries the published counts, was read in full. |
| web_search (cluster catalysts) | ok | One search per cluster; every cluster leader carries a dated source in section 2. Where no catalyst could be sourced the name is published with levels and no story. |

## 11. Open research queue

- Whether the cyber bid survives the FOMC minutes: the 13 cyber stocks' median book is 1.1% of ADV, so a fade into 14:00 ET would leave a thin, not liquid, tape.
- JLHL's 32% gap needs a company event or it is a float event; the 29 December session traded 29,677 shares and no announcement surfaced.
- SHAZ's US$2.5bn contracted total is a company statement; watch the next filing for the cash mechanics behind the US$230m prepayment and the senior-debt paydown.
- The tail screen's floor (400 of 2,318) hides names that printed hard inside a 15% band; a wider pull is a capacity question, not a strategy question.
- Yesterday's review cleared 5 of 14 setups (WORKED 5, HELD 1, BROKE 8); the eight BROKE names each traded through their published invalidation, and seven of them were gap-up setups whose prior close broke, which is the same failure mode as this morning's thin books.
