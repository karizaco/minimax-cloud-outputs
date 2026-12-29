# Exceptions — 2026-12-24

**Source:** derived read of the session's artifacts, `derived/2026-12-24/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-12-24 · 13 exception(s), 79 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 15:50 | Stocks in play (pre-close) | missing | no artifact and no skip marker |
| 09:50 | Pre-open feed 09:50 | skip reason contradicts the calendar | the market is closed - the scanner's pre-market anchor is stale: 33/515 priced rows match the scanner's own close (floor |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 2`, artifact `daily-briefs/2026-12-24-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-24-reactions-settled.md` |
| 16:05 | Earnings bell read | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-24-reactions-bell.md` |
| 22:30 | Post-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-24-post-market.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 11 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| UUUU | 4 | screen, gap_brief, options_flow, reactions |
| CMRC | 3 | gap_brief, options_flow, reactions |
| MP | 3 | gap_brief, options_flow, reactions |
| XIFR | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ATER | Aterian Inc | -31.85 | $600M |
| LIS | LIS Technologies Inc | +25.16 | $705M |
| AGLT | Agility Robotics Inc | +22.83 | $4.3B |
| EOSE | Eos Energy Enterprises Inc - Class A | +17.01 | $626M |
| ENVX | Enovix Corporation | +16.81 | $305M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-24-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| XIFR | +93.74 |
| CMRC | +26.46 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FUSE | 19.67 (sign flip) | NTRT #25 -7.22; brief #26 +12.45 |
| ALZN | 9.62 (sign flip) | NTRT #25 +5.07; brief #26 -4.55 |
| PRQR | 9.40 (sign flip) | NTRT #25 +5.47; brief #26 -3.93 |
| FFTT | 8.98 (sign flip) | NTRT #25 -3.62; brief #26 +5.36 |
| SDA | 6.79 (sign flip) | NTRT #25 -3.43; brief #26 +3.36 |
| RETO | 32.98 | NTRT #25 -92.38; brief #26 -59.40; pre-open #92a -59.60 |
| JUNS | 11.06 | NTRT #25 +34.86; brief #26 +45.92; pre-open #92a +36.73 |
| AMOD | 9.08 | NTRT #25 +24.60; brief #26 +19.20; pre-open #92a +15.52 |
| VIDA | 9.08 | NTRT #25 +8.84; brief #26 -0.24 |
| UONEK | 7.67 | NTRT #25 +10.89; brief #26 +3.22 |
| EHGO | 7.32 | NTRT #25 +33.96; brief #26 +40.21; pre-open #92a +41.28 |
| COOT | 7.20 | NTRT #25 -6.24; brief #26 +0.96 |

... and 50 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| FBLG | 139.00 | NTRT #25: Directors disclosed private-placement purchases of ~3.8M shares (~$202,300) after the $1.9 | pre-open #92a |
| XIFR | 96.01 | NTRT #25: Ares Management to acquire XPLR Infrastructure for $11.00/unit in cash - a ~100% premium t | earnings #15, pre-open #92a |
| RETO | 92.38 | NTRT #25: $6M registered direct offering priced Dec 24, days after the 1-for-50 reverse split took e | pre-open #92a |
| CLRB | 83.08 | NTRT #25: Complete response and 37.1-month survival in a heavily pretreated relapsed PCNSL patient o | pre-open #92a |
| JUNS | 45.92 | NTRT #25: Vibes Therapeutics acquisition completed with an $80M private placement; amended 8-K with  | pre-open #92a |
| RGP | 32.18 | NTRT #25: Agreed to sell its Countsy business for $74M cash (~$60M net); Q2 results due Jan 6 | pre-open #92a |
| CMRC | 26.77 | NTRT #25: Haveli Investments to acquire Commerce.com for $4.15/share in cash (~$380M enterprise valu | earnings #15 |
| AMOD | 24.60 | NTRT #25: All warrants cash-exercised by ten non-US investors for ~$225M gross proceeds (Dec 23) | pre-open #92a |
| OMSW | 21.11 | NTRT #25: $8M registered direct offering closed Dec 22 - dilution | pre-open #92a |
| CJMB | 18.01 | NTRT #25: Nasdaq Hearings Panel granted the appeal for continued listing (Dec 23) - the stock fell a | pre-open #92a |

**What this means.** The routines pull at different minutes, so some spread is the tape
moving, not an error. What a reader should take from it: the same name will appear with
different numbers in different files, and the file with the later pull is the fresher one.
A sign flip is worth checking, because it usually means one routine measured from the
wrong reference close.

## Method and caveats

| Rule | Threshold |
|---|---|
| gap conflict | at least two routines priced the name, one moved >= 3%; spread >= max(1.5 pp, 15% of the move), or opposite signs both beyond 1% |
| unexplained settled move | `us-eod` absolute change >= 15%, cap >= $300M, ADV >= $2M, no catalyst in any routine |
| not looked up | `earnings/<date>-reactions.md` catalyst cell says no lookup, absolute pre-market move >= 15% |
| confirmed | `confirmation.csv` n_families >= 3 |
| fleet | `_fleetview.fleet_status`: the schedule in `scripts/build_run_ledger.py`, the skip markers, the run records |

