# Ledger — what every routine saw on 2026-12-17

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-17/{master,focus,tier-a}.csv`, `earnings/2026-12-17-reactions.md`, `us-eod/2026-12-17.csv`, `us-stocks-in-play/2026-12-17-candidates.csv`, `options-flow/2026-12-17.md` · **Built:** 2026-12-28 · **Covers:** 1941 name(s) any routine mentioned; 1434 seen by two or more · read-only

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
>    - 202 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1096 | 56% |
| `earnings` | 211 | 11% |
| `eod` | 1325 | 68% |
| `in_play` | 1511 | 78% |
| `options_flow` | 37 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 211 | 1730 |
| `settled_change_pct` | 1324 | 617 |
| `catalyst` | 211 | 1730 |
| `sector` | 1498 | 443 |
| `rvol` | 1511 | 430 |
| `gap_verdict` | 1511 | 430 |
| `options_own_history_ratio` | 30 | 1911 |
| `gap_outcome` | 211 | 1730 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1730 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 202 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 9 | the scanner published a catalyst with a source |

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
| BMNR | 5 | +7.79 | +17.58 | `extended` | B | 0.84 | yes | not_looked_up |
| NVDA | 5 | +4.85 | +11.94 | `extended` | TECH_WATCH | 1.28 | yes | not_looked_up |
| AMD | 5 | +3.99 | +11.69 | `extended` | TECH_WATCH | 1.14 | yes | not_looked_up |
| MRVL | 5 | +4.00 | +11.06 | `extended` | TECH_WATCH | 1.31 | yes | not_looked_up |
| MRNA | 5 | +22.95 | +9.65 | `faded` | A | 5.24 | yes | not_looked_up |
| CRWV | 5 | +6.02 | +9.55 | `extended` | TECH_WATCH | 1.22 | yes | not_looked_up |
| MSTR | 5 | +6.68 | +9.54 | `extended` | B | 0.72 | yes | not_looked_up |
| INTC | 5 | +2.58 | +9.45 | `extended` | TECH_WATCH | 1.12 | yes | not_looked_up |
| MU | 5 | +2.66 | +7.37 | `extended` | TECH_WATCH | 1.04 | yes | sourced |
| ORCL | 5 | +3.33 | +6.85 | `extended` | B | 0.81 | yes | sourced |
| GOOGL | 5 | +2.09 | +5.26 | `extended` | B | 0.86 | yes | not_looked_up |
| GOOG | 5 | +2.10 | +5.12 | `extended` | B | 0.90 | yes | not_looked_up |
| ANT | 5 | +2.97 | +4.56 | `extended` | B | 0.93 | yes | not_looked_up |
| WOLF | 4 | +4.44 | +36.75 | `extended` | A | 6.47 | no | not_looked_up |
| BRUN | 4 | +8.45 | +30.07 | `extended` | TECH_WATCH | 3.23 | no | not_looked_up |
| AGLT | 4 | +2.14 | +23.59 | `extended` | A | 2.14 | no | not_looked_up |
| ADRX | 4 | -4.98 | +15.97 | `reversed` | B | 0.63 | no | not_looked_up |
| CRDO | 4 | +4.50 | +15.75 | `extended` | TECH_WATCH | 1.39 | no | not_looked_up |
| ALAB | 4 | +5.73 | +14.71 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| PENG | 4 | +6.06 | +14.10 | `extended` | TECH_WATCH | 1.08 | no | not_looked_up |
| SITM | 4 | +5.32 | +13.92 | `extended` | TECH_WATCH | 1.34 | no | not_looked_up |
| AMBQ | 4 | +4.87 | +13.74 | `extended` | TECH_WATCH | 1.40 | no | not_looked_up |
| INFQ | 4 | +3.76 | +13.71 | `extended` | B | 0.68 | no | not_looked_up |
| KMX | 4 | +7.85 | +13.69 | `extended` | A | 2.64 | no | sourced |
| MXL | 4 | +6.36 | +13.69 | `extended` | TECH_WATCH | 1.43 | no | not_looked_up |
| ONDS | 4 | +5.00 | +13.38 | `extended` | TECH_WATCH | 1.43 | no | not_looked_up |
| CIFR | 4 | +4.10 | +13.33 | `extended` | SOFT_A | 1.61 | no | not_looked_up |
| ALGM | 4 | +4.72 | +13.26 | `extended` | TECH_WATCH | 1.44 | no | not_looked_up |
| AEHR | 4 | +5.51 | +13.19 | `extended` | TECH_WATCH | 1.05 | no | not_looked_up |
| ABSI | 4 | +4.57 | +13.12 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| ASTS | 4 | +5.65 | +12.82 | `extended` | TECH_WATCH | 1.34 | no | not_looked_up |
| ASST | 4 | +8.10 | +12.78 | `extended` | B | 0.68 | no | not_looked_up |
| TEM | 4 | +9.65 | +12.65 | `extended` | TECH_WATCH | 1.79 | no | not_looked_up |
| RXRX | 4 | +6.30 | +12.43 | `extended` | TECH_WATCH | 1.53 | no | not_looked_up |
| HOOD | 4 | +5.19 | +12.12 | `extended` | TECH_WATCH | 1.14 | no | not_looked_up |
| AAOI | 4 | +5.15 | +12.03 | `extended` | TECH_WATCH | 1.46 | no | not_looked_up |
| TTMI | 4 | +5.79 | +11.97 | `extended` | TECH_WATCH | 1.45 | no | not_looked_up |
| SHAZ | 4 | +4.76 | +11.83 | `extended` | TECH_WATCH | 1.73 | no | not_looked_up |
| MPWR | 4 | +4.15 | +11.51 | `extended` | TECH_WATCH | 1.11 | no | not_looked_up |
| USAR | 4 | +6.72 | +11.44 | `extended` | TECH_WATCH | 1.42 | no | not_looked_up |

*586 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-17/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

