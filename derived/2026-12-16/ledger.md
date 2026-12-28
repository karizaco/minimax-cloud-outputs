# Ledger — what every routine saw on 2026-12-16

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-16/{master,focus,tier-a}.csv`, `earnings/2026-12-16-reactions.md`, `us-eod/2026-12-16.csv`, `us-stocks-in-play/2026-12-16-candidates.csv`, `options-flow/2026-12-16.md` · **Built:** 2026-12-28 · **Covers:** 1381 name(s) any routine mentioned; 1110 seen by two or more · read-only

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
>    - 78 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 809 | 59% |
| `earnings` | 80 | 6% |
| `eod` | 1040 | 75% |
| `in_play` | 943 | 68% |
| `options_flow` | 39 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 80 | 1301 |
| `settled_change_pct` | 1040 | 341 |
| `catalyst` | 80 | 1301 |
| `sector` | 1165 | 216 |
| `rvol` | 943 | 438 |
| `gap_verdict` | 943 | 438 |
| `options_own_history_ratio` | 35 | 1346 |
| `gap_outcome` | 80 | 1301 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1301 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 78 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 2 | the scanner published a catalyst with a source |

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
| AMD | 5 | +5.45 | +9.26 | `extended` | TECH_WATCH | 1.15 | yes | not_looked_up |
| MU | 5 | +4.38 | +7.66 | `extended` | SOFT_A | 1.04 | yes | not_looked_up |
| AVGO | 5 | +2.50 | +2.80 | `extended` | TECH_WATCH | 1.00 | yes | sourced |
| ANNX | 4 | -38.59 | -44.48 | `extended` | A | 5.49 | yes | not_looked_up |
| ALKS | 4 | +15.45 | +27.10 | `extended` | A | 5.86 | no | not_looked_up |
| FRVO | 4 | +2.21 | +22.56 | `extended` | A | 2.87 | no | not_looked_up |
| JBL | 4 | +13.85 | +20.77 | `extended` | A | 3.21 | no | sourced |
| CBRS | 4 | +5.52 | +16.97 | `extended` | TECH_WATCH | 1.82 | no | not_looked_up |
| ABSI | 4 | +5.34 | +14.51 | `extended` | TECH_WATCH | 1.89 | no | not_looked_up |
| TWST | 4 | +2.03 | +14.30 | `extended` | B | 0.74 | no | not_looked_up |
| CRWV | 4 | +4.90 | +14.21 | `extended` | TECH_WATCH | 1.36 | no | not_looked_up |
| GRAL | 4 | +7.73 | +13.98 | `extended` | A | 2.07 | no | not_looked_up |
| AEHR | 4 | +5.38 | +12.08 | `extended` | B | 0.92 | no | not_looked_up |
| MXL | 4 | +5.64 | +11.88 | `extended` | B | 1.00 | no | not_looked_up |
| SNDK | 4 | +3.79 | +11.82 | `extended` | B | 0.90 | no | not_looked_up |
| STX | 4 | +4.28 | +11.18 | `extended` | TECH_WATCH | 1.17 | no | not_looked_up |
| WDC | 4 | +4.27 | +11.08 | `extended` | TECH_WATCH | 1.45 | no | not_looked_up |
| CRDO | 4 | +5.33 | +9.76 | `extended` | B | 0.94 | no | not_looked_up |
| AMC | 4 | — | -9.70 | — | TECH_WATCH | 1.65 | yes | — |
| WULF | 4 | +2.93 | +9.63 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| GEV | 4 | +2.93 | +8.58 | `extended` | B | 0.87 | no | not_looked_up |
| PRAX | 4 | -13.82 | -8.54 | `held` | A | 3.56 | no | not_looked_up |
| LPTH | 4 | +5.90 | +8.50 | `extended` | TECH_WATCH | 1.27 | no | not_looked_up |
| DELL | 4 | +3.66 | +8.18 | `extended` | B | 0.80 | no | not_looked_up |
| LRCX | 4 | +4.10 | +7.94 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| QCOM | 4 | +2.79 | +7.68 | `extended` | TECH_WATCH | 1.52 | no | not_looked_up |
| PENG | 4 | +5.24 | +7.45 | `extended` | TECH_WATCH | 1.07 | no | not_looked_up |
| SANM | 4 | +4.20 | +7.28 | `extended` | B | 0.80 | no | not_looked_up |
| ANET | 4 | +3.42 | +7.14 | `extended` | B | 0.92 | no | not_looked_up |
| MRVL | 4 | +4.38 | +6.71 | `extended` | B | 0.89 | no | not_looked_up |
| GLW | 4 | +3.58 | +6.50 | `extended` | B | 0.94 | no | not_looked_up |
| FFIV | 4 | +2.27 | +6.38 | `extended` | TECH_WATCH | 1.38 | no | not_looked_up |
| KLAC | 4 | +4.45 | +6.25 | `extended` | B | 0.94 | no | not_looked_up |
| WOLF | 4 | +4.22 | +6.19 | `extended` | TECH_WATCH | 1.31 | no | not_looked_up |
| RBRK | 4 | +2.12 | +6.18 | `extended` | B | 0.58 | no | not_looked_up |
| WYFI | 4 | +5.14 | +5.80 | `extended` | B | 0.64 | no | not_looked_up |
| RKLB | 4 | — | -5.65 | — | A | 3.38 | yes | — |
| TXN | 4 | +2.74 | +5.49 | `extended` | TECH_WATCH | 1.17 | no | not_looked_up |
| MSTR | 4 | — | -5.38 | — | TECH_WATCH | 1.03 | yes | — |
| USAR | 4 | — | -5.29 | — | TECH_WATCH | 1.19 | yes | — |

*317 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-16/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

