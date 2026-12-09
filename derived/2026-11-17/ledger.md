# Ledger — what every routine saw on 2026-11-17

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-17/{master,focus,tier-a}.csv`, `earnings/2026-11-17-reactions.md`, `us-eod/2026-11-17.csv`, `us-stocks-in-play/2026-11-17-candidates.csv`, `options-flow/2026-11-17.md` · **Built:** 2026-12-09 · **Covers:** 1690 name(s) any routine mentioned; 1438 seen by two or more · read-only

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
>    - 64 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1150 | 68% |
| `earnings` | 77 | 5% |
| `eod` | 1390 | 82% |
| `in_play` | 762 | 45% |
| `options_flow` | 40 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 77 | 1613 |
| `settled_change_pct` | 1384 | 306 |
| `catalyst` | 77 | 1613 |
| `sector` | 1553 | 137 |
| `rvol` | 762 | 928 |
| `gap_verdict` | 762 | 928 |
| `options_own_history_ratio` | 29 | 1661 |
| `gap_outcome` | 77 | 1613 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1613 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 64 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 13 | the scanner published a catalyst with a source |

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
| SLS | 5 | +7.10 | +156.40 | `extended` | A | 17.52 | yes | sourced |
| RCAT | 5 | -36.26 | -31.73 | `held` | A | 4.65 | yes | sourced |
| MRVL | 5 | +5.20 | +2.27 | `faded` | SOFT_A | 0.65 | yes | not_looked_up |
| LUCK | 4 | +14.16 | +25.90 | `extended` | TECH_WATCH | 20.54 | no | not_looked_up |
| NXT | 4 | +2.45 | -12.13 | `reversed` | TECH_WATCH | 1.09 | no | not_looked_up |
| RYTM | 4 | -3.24 | +8.46 | `reversed` | B | 0.84 | no | not_looked_up |
| IONQ | 4 | — | -6.19 | — | B | 0.95 | yes | — |
| UNH | 4 | -2.60 | -5.41 | `extended` | SOFT_A | 1.24 | no | not_looked_up |
| CAI | 4 | +6.62 | -5.05 | `reversed` | B | 0.97 | no | not_looked_up |
| BELFB | 4 | +2.29 | +4.80 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| QNT | 4 | +2.36 | +4.03 | `extended` | TECH_WATCH | 1.24 | no | not_looked_up |
| MRNA | 4 | +2.08 | -3.95 | `reversed` | B | 0.77 | no | not_looked_up |
| SOFI | 4 | — | -3.84 | — | TECH_WATCH | 1.01 | yes | — |
| COHR | 4 | +9.50 | +3.69 | `faded` | SOFT_A | 0.86 | no | not_looked_up |
| VIAV | 4 | +2.68 | +3.62 | `extended` | B | 0.74 | no | not_looked_up |
| SMCI | 4 | +2.30 | -3.56 | `reversed` | SOFT_A | 0.81 | no | not_looked_up |
| NVTS | 4 | +2.25 | -3.55 | `reversed` | B | 0.72 | no | not_looked_up |
| MP | 4 | +3.33 | -3.46 | `reversed` | B | 0.76 | no | not_looked_up |
| ORCL | 4 | — | -3.36 | — | B | 0.49 | yes | — |
| MARA | 4 | — | -3.31 | — | SOFT_A | 0.59 | yes | — |
| CVS | 4 | -2.46 | -3.16 | `extended` | SOFT_A | 0.71 | no | not_looked_up |
| FPS | 4 | +3.16 | +3.11 | `held` | B | 0.83 | no | sourced |
| CRDO | 4 | +4.90 | +2.73 | `held` | B | 0.72 | no | not_looked_up |
| LITE | 4 | +5.66 | +2.56 | `faded` | SOFT_A | 0.69 | no | not_looked_up |
| APLD | 4 | +2.06 | -2.47 | `reversed` | B | 0.72 | no | not_looked_up |
| AEHR | 4 | +2.59 | -2.43 | `reversed` | B | 0.60 | no | not_looked_up |
| PRG | 4 | -3.94 | -2.35 | `held` | B | 0.77 | no | not_looked_up |
| TTMI | 4 | +3.27 | -2.21 | `reversed` | B | 0.65 | no | not_looked_up |
| BE | 4 | +3.34 | -2.14 | `reversed` | B | 0.67 | no | not_looked_up |
| TEM | 4 | +5.09 | -2.05 | `reversed` | B | 0.91 | no | not_looked_up |
| MXL | 4 | +2.94 | -1.06 | `reversed` | B | 0.84 | no | not_looked_up |
| VICR | 4 | +2.83 | -1.02 | `reversed` | B | 0.82 | no | not_looked_up |
| MU | 4 | +2.00 | -0.92 | `reversed` | master | — | yes | not_looked_up |
| PENG | 4 | +2.87 | -0.88 | `reversed` | B | 0.52 | no | not_looked_up |
| GRAL | 4 | +2.38 | +0.28 | `faded` | B | 0.80 | no | not_looked_up |
| AMD | 4 | +2.70 | -0.18 | `faded` | master | — | yes | not_looked_up |
| AAOI | 4 | +8.41 | +0.13 | `flat` | SOFT_A | 0.88 | no | not_looked_up |
| CRWV | 4 | +2.00 | +0.02 | `flat` | master | — | yes | sourced |
| IREN | 4 | +2.62 | — | `no_close` | SOFT_A | 0.89 | yes | not_looked_up |
| ELA | 3 | — | +19.53 | — | TECH_WATCH | 2.87 | no | — |

*209 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-17/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

