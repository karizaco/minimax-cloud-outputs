# Ledger — what every routine saw on 2026-11-19

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-19/{master,focus,tier-a}.csv`, `earnings/2026-11-19-reactions.md`, `us-eod/2026-11-19.csv`, `us-stocks-in-play/2026-11-19-candidates.csv`, `options-flow/2026-11-19.md` · **Built:** 2026-12-09 · **Covers:** 1859 name(s) any routine mentioned; 1586 seen by two or more · read-only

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
>    - 113 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1129 | 61% |
| `earnings` | 133 | 7% |
| `eod` | 1528 | 82% |
| `in_play` | 1085 | 58% |
| `options_flow` | 37 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 133 | 1726 |
| `settled_change_pct` | 1523 | 336 |
| `catalyst` | 133 | 1726 |
| `sector` | 1676 | 183 |
| `rvol` | 1061 | 798 |
| `gap_verdict` | 1084 | 775 |
| `options_own_history_ratio` | 32 | 1827 |
| `gap_outcome` | 133 | 1726 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1726 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 113 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 20 | the scanner published a catalyst with a source |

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
| SLS | 5 | -20.89 | -17.21 | `held` | C | 1.71 | yes | sourced |
| AMD | 5 | +2.83 | -7.72 | `reversed` | SOFT_A | 1.49 | yes | not_looked_up |
| MRVL | 5 | +4.29 | -4.81 | `reversed` | SOFT_A | 0.95 | yes | not_looked_up |
| AMZN | 5 | +2.33 | -3.85 | `reversed` | SOFT_A | 1.15 | yes | not_looked_up |
| WULF | 5 | +5.42 | -3.50 | `reversed` | TECH_WATCH | 1.07 | yes | not_looked_up |
| GOOGL | 5 | +3.86 | -3.44 | `reversed` | SOFT_A | 1.41 | yes | not_looked_up |
| RIOT | 5 | +5.76 | -2.80 | `reversed` | TECH_WATCH | 1.12 | yes | not_looked_up |
| MU | 5 | +4.91 | -2.11 | `reversed` | SOFT_A | 0.95 | yes | not_looked_up |
| FRMI | 4 | — | -16.26 | — | B | 0.81 | yes | — |
| WSM | 4 | +5.79 | -15.08 | `reversed` | A | 4.27 | no | sourced |
| CBRS | 4 | +3.07 | -7.64 | `reversed` | B | 0.80 | no | sourced |
| XMTR | 4 | +2.93 | -7.55 | `reversed` | B | 0.86 | no | not_looked_up |
| GLXY | 4 | +5.16 | -7.51 | `reversed` | TECH_WATCH | 1.01 | no | not_looked_up |
| SHAZ | 4 | +7.05 | -6.59 | `reversed` | B | 0.99 | no | sourced |
| CAKE | 4 | -3.37 | -6.50 | `extended` | TECH_WATCH | 1.50 | no | not_looked_up |
| PANW | 4 | +9.64 | +6.44 | `held` | A | 2.48 | no | sourced |
| TTD | 4 | +2.13 | -6.19 | `reversed` | B | 0.70 | no | not_looked_up |
| CRWV | 4 | +6.17 | -6.11 | `reversed` | SOFT_A | 0.95 | no | not_looked_up |
| UMAC | 4 | +7.28 | +5.84 | `held` | TECH_WATCH | 1.31 | no | not_looked_up |
| FSLY | 4 | +3.69 | -5.81 | `reversed` | TECH_WATCH | 1.03 | no | not_looked_up |
| OKTA | 4 | +4.63 | +5.78 | `extended` | TECH_WATCH | 1.80 | no | not_looked_up |
| NTSK | 4 | +4.66 | +5.49 | `extended` | TECH_WATCH | 1.77 | no | not_looked_up |
| QBTS | 4 | +4.16 | -4.94 | `reversed` | TECH_WATCH | 1.01 | no | not_looked_up |
| CORZ | 4 | +4.70 | -4.91 | `reversed` | TECH_WATCH | 1.10 | no | not_looked_up |
| MARA | 4 | — | -4.80 | — | B | 0.84 | yes | — |
| MSTR | 4 | +4.20 | -4.64 | `reversed` | TECH_WATCH | 1.21 | no | not_looked_up |
| FLY | 4 | +4.79 | -4.55 | `reversed` | B | 0.56 | no | not_looked_up |
| HL | 4 | — | -4.46 | — | TECH_WATCH | 1.16 | yes | — |
| SKYD | 4 | +2.11 | -4.37 | `reversed` | TECH_WATCH | 1.14 | no | not_looked_up |
| RIVN | 4 | — | -4.32 | — | TECH_WATCH | 1.21 | yes | — |
| ONDS | 4 | — | -4.30 | — | B | 0.71 | yes | — |
| P | 4 | +6.49 | +4.26 | `held` | TECH_WATCH | 2.27 | no | sourced |
| RBRK | 4 | +5.45 | +4.18 | `held` | TECH_WATCH | 1.72 | no | not_looked_up |
| TWST | 4 | +3.01 | -4.12 | `reversed` | B | 0.86 | no | sourced |
| SOFI | 4 | — | -4.11 | — | TECH_WATCH | 1.17 | yes | — |
| BFLY | 4 | +2.14 | -4.02 | `reversed` | B | 0.93 | no | not_looked_up |
| ZS | 4 | +4.33 | +3.99 | `held` | TECH_WATCH | 1.71 | no | not_looked_up |
| RKLB | 4 | +4.58 | -3.92 | `reversed` | B | 0.71 | no | not_looked_up |
| OUST | 4 | +4.95 | -3.89 | `reversed` | TECH_WATCH | 1.01 | no | not_looked_up |
| LRCX | 4 | +4.30 | -3.78 | `reversed` | B | 0.93 | no | not_looked_up |

*334 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-19/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

