# Ledger — what every routine saw on 2026-11-23

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-23/{master,focus,tier-a}.csv`, `earnings/2026-11-23-reactions.md`, `us-eod/2026-11-23.csv`, `us-stocks-in-play/2026-11-23-candidates.csv`, `options-flow/2026-11-23.md` · **Built:** 2026-12-09 · **Covers:** 3156 name(s) any routine mentioned; 2210 seen by two or more · read-only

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
>    - 325 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1477 | 47% |
| `earnings` | 339 | 11% |
| `eod` | 2035 | 64% |
| `in_play` | 2564 | 81% |
| `options_flow` | 40 | 1% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 339 | 2817 |
| `settled_change_pct` | 2034 | 1122 |
| `catalyst` | 339 | 2817 |
| `sector` | 2292 | 864 |
| `rvol` | 2536 | 620 |
| `gap_verdict` | 2564 | 592 |
| `options_own_history_ratio` | 33 | 3123 |
| `gap_outcome` | 339 | 2817 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 2817 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 325 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 14 | the scanner published a catalyst with a source |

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
| CAPR | 5 | -74.57 | -74.70 | `held` | A | 4.44 | yes | not_looked_up |
| NVDA | 5 | +8.03 | +31.52 | `extended` | SOFT_A | 1.72 | yes | sourced |
| APLD | 5 | +14.07 | +20.28 | `extended` | SOFT_A | 1.76 | yes | not_looked_up |
| MU | 5 | +5.24 | +19.04 | `extended` | TECH_WATCH | 1.46 | yes | not_looked_up |
| SMCI | 5 | +6.56 | +13.30 | `extended` | SOFT_A | 1.24 | yes | not_looked_up |
| ORCL | 5 | +4.40 | +12.45 | `extended` | SOFT_A | 1.30 | yes | not_looked_up |
| TSLA | 5 | +4.80 | +11.48 | `extended` | SOFT_A | 1.44 | yes | not_looked_up |
| PLTR | 5 | +4.56 | +11.08 | `extended` | SOFT_A | 1.58 | yes | not_looked_up |
| WULF | 5 | +6.21 | +10.76 | `extended` | SOFT_A | 1.26 | yes | not_looked_up |
| RIVN | 5 | +4.55 | +8.62 | `extended` | TECH_WATCH | 1.15 | yes | not_looked_up |
| AMD | 5 | +4.35 | +6.86 | `extended` | SOFT_A | 0.99 | yes | not_looked_up |
| HL | 5 | +6.47 | +6.57 | `held` | TECH_WATCH | 1.10 | yes | not_looked_up |
| GOOGL | 5 | +5.34 | +6.33 | `extended` | TECH_WATCH | 1.16 | yes | not_looked_up |
| GOOG | 5 | +5.08 | +5.87 | `extended` | TECH_WATCH | 1.31 | yes | not_looked_up |
| SPCX | 5 | +2.86 | +4.38 | `extended` | B | 0.94 | yes | not_looked_up |
| AMZN | 5 | +3.02 | +3.48 | `extended` | SOFT_A | 1.14 | yes | not_looked_up |
| AVGO | 5 | +4.81 | +3.02 | `held` | SOFT_A | 1.19 | yes | not_looked_up |
| MSFT | 5 | +2.99 | +1.65 | `held` | B | 0.79 | yes | not_looked_up |
| KYMR | 4 | +33.30 | +30.44 | `held` | A | 8.84 | no | not_looked_up |
| AXTI | 4 | +8.08 | +24.37 | `extended` | SOFT_A | 1.28 | no | not_looked_up |
| ALAB | 4 | +7.39 | +23.12 | `extended` | TECH_WATCH | 1.61 | no | not_looked_up |
| CRDO | 4 | +7.62 | +22.67 | `extended` | SOFT_A | 1.41 | no | not_looked_up |
| CRWV | 4 | +7.25 | +22.32 | `extended` | SOFT_A | 1.13 | no | not_looked_up |
| AEHR | 4 | +7.91 | +21.76 | `extended` | SOFT_A | 1.10 | no | not_looked_up |
| SITM | 4 | +7.76 | +21.48 | `extended` | TECH_WATCH | 1.63 | no | not_looked_up |
| MXL | 4 | +7.43 | +21.38 | `extended` | SOFT_A | 1.35 | no | not_looked_up |
| RMIX | 4 | +6.67 | +21.03 | `extended` | TECH_WATCH | 1.20 | no | not_looked_up |
| DELL | 4 | +7.55 | +20.83 | `extended` | SOFT_A | 1.77 | no | not_looked_up |
| NVTS | 4 | +8.06 | +20.56 | `extended` | SOFT_A | 1.26 | no | not_looked_up |
| CBRS | 4 | +5.80 | +19.16 | `extended` | SOFT_A | 0.96 | no | not_looked_up |
| QMCO | 4 | +6.71 | +18.99 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| SMTC | 4 | +9.04 | +18.79 | `extended` | TECH_WATCH | 1.95 | no | sourced |
| MTSI | 4 | +6.39 | +18.68 | `extended` | B | 0.97 | no | not_looked_up |
| MRVL | 4 | +5.64 | +18.32 | `extended` | SOFT_A | 1.28 | no | not_looked_up |
| LITE | 4 | +5.65 | +18.22 | `extended` | SOFT_A | 1.23 | no | not_looked_up |
| DOCN | 4 | +6.79 | +18.16 | `extended` | TECH_WATCH | 1.02 | no | not_looked_up |
| BE | 4 | +6.14 | +18.12 | `extended` | SOFT_A | 1.31 | no | not_looked_up |
| HPE | 4 | +7.02 | +18.09 | `extended` | SOFT_A | 2.51 | no | sourced |
| AVR | 4 | +7.82 | +17.84 | `extended` | TECH_WATCH | 1.89 | no | not_looked_up |
| ZS | 4 | +19.98 | +17.66 | `held` | C | 8.09 | no | not_looked_up |

*796 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-23/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

