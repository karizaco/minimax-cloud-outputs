# Ledger — what every routine saw on 2026-11-18

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-18/{master,focus,tier-a}.csv`, `earnings/2026-11-18-reactions.md`, `us-eod/2026-11-18.csv`, `us-stocks-in-play/2026-11-18-candidates.csv`, `options-flow/2026-11-18.md` · **Built:** 2026-12-09 · **Covers:** 1802 name(s) any routine mentioned; 1439 seen by two or more · read-only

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
>    - 37 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1179 | 65% |
| `earnings` | 49 | 3% |
| `eod` | 1377 | 76% |
| `in_play` | 945 | 52% |
| `options_flow` | 41 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 49 | 1753 |
| `settled_change_pct` | 1372 | 430 |
| `catalyst` | 49 | 1753 |
| `sector` | 1540 | 262 |
| `rvol` | 931 | 871 |
| `gap_verdict` | 945 | 857 |
| `options_own_history_ratio` | 33 | 1769 |
| `gap_outcome` | 49 | 1753 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1753 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 37 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 12 | the scanner published a catalyst with a source |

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
| FCX | 5 | -3.24 | -7.03 | `extended` | SOFT_A | 1.99 | yes | not_looked_up |
| BRBR | 4 | +8.99 | +23.96 | `extended` | A | 3.88 | no | sourced |
| AAOI | 4 | -9.95 | -9.80 | `held` | C | 1.24 | no | not_looked_up |
| TJX | 4 | +6.28 | +8.01 | `extended` | A | 2.24 | no | sourced |
| FUN | 4 | -2.19 | +7.56 | `reversed` | B | 0.70 | no | not_looked_up |
| CDE | 4 | — | -7.06 | — | TECH_WATCH | 1.11 | yes | — |
| HL | 4 | — | -6.71 | — | TECH_WATCH | 1.22 | yes | — |
| SLS | 4 | — | -6.27 | — | TECH_WATCH | 1.97 | yes | — |
| TTWO | 4 | +6.05 | +6.23 | `held` | A | 2.29 | no | not_looked_up |
| IONQ | 4 | +2.21 | -5.51 | `reversed` | B | 0.97 | no | not_looked_up |
| GENB | 4 | +3.15 | +5.49 | `extended` | TECH_WATCH | 1.19 | no | sourced |
| PRMB | 4 | -5.36 | -5.40 | `held` | C | 4.05 | no | not_looked_up |
| SVRA | 4 | +5.79 | +5.36 | `held` | TECH_WATCH | 1.52 | no | not_looked_up |
| PATH | 4 | — | -5.32 | — | SOFT_A | 1.89 | yes | — |
| AMD | 4 | — | +5.30 | — | SOFT_A | 0.68 | yes | — |
| QBTS | 4 | +3.47 | -4.83 | `reversed` | B | 0.78 | no | not_looked_up |
| FLY | 4 | +2.19 | -4.66 | `reversed` | B | 0.42 | no | not_looked_up |
| CRWV | 4 | — | -4.13 | — | SOFT_A | 0.73 | yes | — |
| MDLN | 4 | — | +3.93 | — | A | 3.72 | yes | — |
| RXRX | 4 | — | +3.86 | — | TECH_WATCH | 1.90 | yes | — |
| AMZN | 4 | — | +3.80 | — | SOFT_A | 0.80 | yes | — |
| FLUT | 4 | +3.41 | -3.55 | `reversed` | B | 0.75 | no | not_looked_up |
| FIX | 4 | +2.45 | +3.54 | `extended` | B | 0.68 | no | not_looked_up |
| NVDA | 4 | +2.85 | -2.89 | `reversed` | master | — | yes | sourced |
| PLUG | 4 | — | +2.86 | — | B | 0.85 | yes | — |
| MTSI | 4 | +2.00 | -2.77 | `reversed` | B | 0.32 | no | not_looked_up |
| CIFR | 4 | — | +2.34 | — | SOFT_A | 0.77 | yes | — |
| STX | 4 | +2.38 | +2.28 | `held` | SOFT_A | 0.69 | no | not_looked_up |
| SMMT | 4 | -3.09 | -1.59 | `held` | TECH_WATCH | 1.53 | no | not_looked_up |
| LOW | 4 | -4.74 | +0.95 | `reversed` | TECH_WATCH | 1.38 | no | sourced |
| COHR | 4 | +3.39 | +0.81 | `faded` | B | 0.53 | no | not_looked_up |
| TNDM | 4 | +5.28 | -0.06 | `faded` | B | 0.73 | no | not_looked_up |
| NUAI | 3 | — | +24.69 | — | TECH_WATCH | 1.52 | no | — |
| RMIX | 3 | — | +24.46 | — | TECH_WATCH | 1.40 | no | — |
| SPWR | 3 | — | +23.67 | — | TECH_WATCH | 4.05 | no | — |
| AGL | 3 | — | -21.21 | — | TECH_WATCH | 3.17 | no | — |
| ARDT | 3 | — | -18.98 | — | A | 5.77 | no | — |
| TENB | 3 | — | +15.75 | — | TECH_WATCH | 1.72 | no | — |
| ITG | 3 | — | +14.53 | — | TECH_WATCH | 1.07 | no | — |
| MFP | 3 | — | +13.95 | — | TECH_WATCH | 2.02 | no | — |

*277 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-18/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

