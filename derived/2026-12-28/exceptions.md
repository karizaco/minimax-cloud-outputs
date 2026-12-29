# Exceptions — 2026-12-28

**Source:** derived read of the session's artifacts, `derived/2026-12-28/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-12-28 · 3 exception(s), 96 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 22:30 | Post-market brief | missing | no artifact and no skip marker |
| 08:45 | NTRT gap brief | late | 21 min after the slot |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 10 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| AGLT | 3 | screen, gap_brief, reactions |
| ANT | 3 | screen, options_flow, reactions |
| IREN | 3 | screen, options_flow, reactions |
| LAES | 3 | gap_brief, options_flow, reactions |
| MP | 3 | gap_brief, options_flow, reactions |
| MSTR | 3 | screen, options_flow, reactions |
| NVDA | 3 | screen, options_flow, reactions |
| SNDK | 3 | screen, options_flow, reactions |
| USAR | 3 | screen, gap_brief, reactions |
| UUUU | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| PDX | PIMCO Energy and Tactical Credit Opportu | -17.58 | $744M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| NSPR | 27.00 (sign flip) | NTRT #25 +23.79; brief #26 -3.21; pre-open #92a -3.21 |
| OMSW | 18.07 (sign flip) | NTRT #25 -7.48; brief #26 +10.59; pre-open #92a +10.59 |
| NXB | 8.70 (sign flip) | NTRT #25 +4.01; brief #26 -4.69; pre-open #92a -4.69 |
| FFR | 8.69 (sign flip) | NTRT #25 +4.64; brief #26 -4.05 |
| SMSI | 8.19 (sign flip) | NTRT #25 -4.55; brief #26 +3.64 |
| BYAH | 7.91 (sign flip) | NTRT #25 -4.76; brief #26 +3.15 |
| DSS | 5.15 (sign flip) | NTRT #25 +3.30; brief #26 -1.85 |
| EVRL | 31.53 | NTRT #25 +70.98; brief #26 +39.45; pre-open #92a +39.45 |
| COOT | 25.00 | NTRT #25 +42.31; brief #26 +67.31; pre-open #92a +67.31 |
| SLBT | 7.58 | NTRT #25 -6.21; brief #26 -13.79; pre-open #92a -13.79 |
| BQ | 7.06 | NTRT #25 -42.31; brief #26 -35.25; pre-open #92a -35.25 |
| EFOI | 6.64 | NTRT #25 -12.45; brief #26 -5.81 |

... and 64 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| RETO | 61.59 | NTRT #25: $6M registered direct offering priced at $2.00 a share - its third raise in three months - | pre-open #92a |
| BQ | 42.31 | NTRT #25: H1 FY2027 results: revenue +16.5% to CNY242.3M (Dec 23) - a positive print on a -34.7% tap | pre-open #92a |
| AXG | 34.18 | NTRT #25: Fell 72.5% on Dec 24 with no company release located; the pre-market print continues that  | pre-open #92a |
| TAOP | 33.70 | NTRT #25: Replaced PKF Littlejohn with Li CPA as auditor amid ongoing control weaknesses (6-K) | pre-open #92a |
| NSPR | 23.79 | NTRT #25: FDA approved the CGuard carotid stent system for carotid artery stenting, letting InspireM | pre-open #92a |
| FOFO | 18.84 | NTRT #25: Non-binding MOU to subscribe for newly issued shares representing 30% of XOX Technology on | pre-open #92a |
| CRML | 15.46 | NTRT #25: Velta (titanium) acquisition plus an LOI to divest it for US$31.5M cash plus purchaser equ | earnings #15, pre-open #92a |
| USAR | 10.25 | NTRT #25: Trump said he would let the China chip bill pass and is allowing the Export Controls Moder | earnings #15 |
| UAMY | 8.39 | NTRT #25: Antimony supply: China's export decision is set for Jan 27 while the US-China truce runs t | earnings #15, pre-open #92a |
| UUUU | 7.56 | NTRT #25: Australian monazite purchase agreement to feed the White Mesa rare-earth magnet supply cha | earnings #15, pre-open #92a |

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

