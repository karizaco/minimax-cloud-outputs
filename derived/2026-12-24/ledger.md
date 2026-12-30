# Ledger — what every routine saw on 2026-12-24

**Source:** derived join over 4 artifact(s): `daily-screens/2026-12-24/{master,focus,tier-a}.csv`, `earnings/2026-12-24-reactions.md`, `us-eod/2026-12-24.csv`, `options-flow/2026-12-24.md` · **Built:** 2026-12-30 · **Covers:** 722 name(s) any routine mentioned; 565 seen by two or more · read-only

> **Read this before the table.**
> 
> 1. **This artifact joins; it does not restate.** Every field is copied from
>    one of the sources above. Nothing is computed from scratch, nothing is
>    scored, and no name is recommended.
> 2. **A blank is a blank, and it is counted.** Where a routine did not see a
>    name, the field is null and appears in the coverage table below. A ledger
>    that filled gaps with guesses would look like the authoritative artifact in
>    this repo while being the least trustworthy one.
> 3. **`unusual_options_flow: null` is not `false`.** Null means the flow screen
>    did not run for this date; false means it ran and did not surface the name.
> 4. **Deviations and degraded paths.**
>    - No in-play candidate file for this date, so no RVol or gap verdict is available.
>    - 21 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 707 | 98% |
| `earnings` | 21 | 3% |
| `eod` | 561 | 78% |
| `in_play` | 0 | 0% |
| `options_flow` | 34 | 5% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 21 | 701 |
| `settled_change_pct` | 559 | 163 |
| `catalyst` | 21 | 701 |
| `sector` | 652 | 70 |
| `rvol` | 0 | 722 |
| `gap_verdict` | 0 | 722 |
| `options_own_history_ratio` | 30 | 692 |
| `gap_outcome` | 21 | 701 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 701 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 21 | the scanner states the lookup was outside its per-run budget |

`not_looked_up` is the row that matters. **It is a budget decision, not a
finding** — the scanner did not check, so the absence of a catalyst says
nothing about whether one exists. No other artifact in this repo distinguishes
those two cases, and a reader of a brief would reasonably assume the second.

## Names three or more routines saw

The rows where this artifact earns its place: a name several independent
routines touched on the same session, with each routine's column beside the
others.

| Ticker | Seen by | Pre-mkt % | Settled chg % | Path | Tier | RVol | Flow | Catalyst |
|---|---|---|---|---|---|---|---|---|
| XIFR | 4 | +93.74 | +95.64 | `extended` | master | — | yes | not_looked_up |
| MP | 4 | -5.61 | +3.69 | `reversed` | master | — | yes | not_looked_up |
| BMNR | 4 | +2.94 | +3.40 | `extended` | master | — | yes | not_looked_up |
| UUUU | 4 | -5.50 | +3.05 | `reversed` | master,focus,tier-a | — | yes | not_looked_up |
| CMRC | 3 | +26.46 | +28.00 | `extended` | — | — | yes | not_looked_up |
| AGLT | 3 | +4.39 | +22.83 | `extended` | master | — | no | not_looked_up |
| ASST | 3 | +4.41 | +7.33 | `extended` | master | — | no | not_looked_up |
| MSTR | 3 | — | +7.31 | — | master | — | yes | — |
| USAR | 3 | -9.75 | +4.72 | `reversed` | master | — | no | not_looked_up |
| ANT | 3 | — | +2.75 | — | master | — | yes | — |
| MARA | 3 | — | +2.73 | — | master | — | yes | — |
| CRWV | 3 | — | +2.35 | — | master,focus | — | yes | — |
| WULF | 3 | — | +1.91 | — | master | — | yes | — |
| ORCL | 3 | +2.14 | +1.87 | `held` | master | — | no | not_looked_up |
| INTC | 3 | — | -1.60 | — | master | — | yes | — |
| PCG | 3 | — | +1.49 | — | master | — | yes | — |
| MU | 3 | — | -1.40 | — | master | — | yes | — |
| MSFT | 3 | — | +1.39 | — | master | — | yes | — |
| NFLX | 3 | — | +1.30 | — | master | — | yes | — |
| ALOY | 3 | -9.19 | -1.28 | `faded` | master,focus | — | no | not_looked_up |
| GOOGL | 3 | — | +1.21 | — | master | — | yes | — |
| HOOD | 3 | — | +1.16 | — | master | — | yes | — |
| NIO | 3 | — | +1.14 | — | master | — | yes | — |
| WMT | 3 | — | +1.14 | — | master | — | yes | — |
| SMCI | 3 | — | +1.02 | — | master | — | yes | — |
| AAPL | 3 | — | +0.96 | — | master | — | yes | — |
| NVDA | 3 | — | +0.71 | — | master | — | yes | — |
| AMZN | 3 | — | +0.37 | — | master | — | yes | — |
| SPCX | 3 | — | +0.19 | — | master | — | yes | — |
| SNDK | 3 | — | +0.16 | — | master | — | yes | — |
| CIFR | 3 | — | -0.14 | — | master | — | yes | — |
| TSLA | 3 | — | -0.13 | — | master | — | yes | — |

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-24/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

