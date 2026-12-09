# Ledger — what every routine saw on 2026-11-27

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-27/{master,focus,tier-a}.csv`, `earnings/2026-11-27-reactions.md`, `us-eod/2026-11-27.csv`, `us-stocks-in-play/2026-11-27-candidates.csv`, `options-flow/2026-11-27.md` · **Built:** 2026-12-09 · **Covers:** 1936 name(s) any routine mentioned; 1542 seen by two or more · read-only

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
>    - 224 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1265 | 65% |
| `earnings` | 231 | 12% |
| `eod` | 1418 | 73% |
| `in_play` | 1070 | 55% |
| `options_flow` | 37 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 231 | 1705 |
| `settled_change_pct` | 1406 | 530 |
| `catalyst` | 231 | 1705 |
| `sector` | 1617 | 319 |
| `rvol` | 1070 | 866 |
| `gap_verdict` | 1070 | 866 |
| `options_own_history_ratio` | 32 | 1904 |
| `gap_outcome` | 231 | 1705 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1705 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 224 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 7 | the scanner published a catalyst with a source |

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
| HL | 5 | +6.39 | +7.63 | `extended` | TECH_WATCH | 0.59 | yes | not_looked_up |
| MU | 5 | +5.78 | +7.60 | `extended` | TECH_WATCH | 0.70 | yes | not_looked_up |
| APLD | 5 | +6.66 | +5.70 | `held` | TECH_WATCH | 0.53 | yes | not_looked_up |
| TSLA | 5 | +2.45 | +5.24 | `extended` | TECH_WATCH | 0.79 | yes | not_looked_up |
| SPCX | 5 | +3.29 | +4.87 | `extended` | TECH_WATCH | 0.49 | yes | not_looked_up |
| AMD | 5 | +4.59 | +4.56 | `held` | B | 0.44 | yes | not_looked_up |
| AMZN | 5 | +2.38 | +3.97 | `extended` | TECH_WATCH | 0.58 | yes | not_looked_up |
| AVGO | 5 | +3.04 | +3.79 | `extended` | TECH_WATCH | 0.49 | yes | not_looked_up |
| MARA | 5 | +5.17 | +3.14 | `held` | TECH_WATCH | 0.57 | yes | not_looked_up |
| MSTR | 5 | +5.23 | +2.08 | `faded` | TECH_WATCH | 0.66 | yes | not_looked_up |
| VERA | 4 | +14.00 | +16.14 | `extended` | A | 2.31 | no | not_looked_up |
| SNDK | 4 | — | +15.96 | — | SOFT_A | 0.86 | yes | — |
| HYMC | 4 | +8.60 | +14.94 | `extended` | TECH_WATCH | 0.53 | no | not_looked_up |
| COHR | 4 | +8.06 | +14.12 | `extended` | TECH_WATCH | 0.72 | no | not_looked_up |
| AXTI | 4 | +9.47 | +13.73 | `extended` | TECH_WATCH | 0.67 | no | not_looked_up |
| AVEX | 4 | +4.75 | +12.81 | `extended` | TECH_WATCH | 0.49 | no | not_looked_up |
| LPTH | 4 | +7.72 | +10.77 | `extended` | TECH_WATCH | 0.54 | no | not_looked_up |
| AAOI | 4 | +9.24 | +10.48 | `extended` | TECH_WATCH | 0.50 | no | not_looked_up |
| UUUU | 4 | +8.25 | +9.99 | `extended` | TECH_WATCH | 0.86 | no | not_looked_up |
| FLNC | 4 | +5.12 | +9.96 | `extended` | TECH_WATCH | 0.85 | no | sourced |
| OUST | 4 | +6.40 | +9.51 | `extended` | TECH_WATCH | 0.61 | no | not_looked_up |
| LUNR | 4 | +7.05 | +9.41 | `extended` | TECH_WATCH | 0.55 | no | not_looked_up |
| INFQ | 4 | +6.47 | +9.20 | `extended` | TECH_WATCH | 0.72 | no | not_looked_up |
| CDE | 4 | +6.47 | +8.77 | `extended` | TECH_WATCH | 0.64 | no | not_looked_up |
| ALAB | 4 | +7.03 | +8.67 | `extended` | TECH_WATCH | 0.59 | no | not_looked_up |
| TTMI | 4 | +7.44 | +8.58 | `extended` | TECH_WATCH | 0.64 | no | not_looked_up |
| PLUG | 4 | — | +8.45 | — | B | 0.39 | yes | — |
| QBTS | 4 | +6.00 | +8.29 | `extended` | TECH_WATCH | 0.85 | no | not_looked_up |
| AMSC | 4 | +3.82 | +8.24 | `extended` | TECH_WATCH | 0.67 | no | not_looked_up |
| CRDO | 4 | +6.21 | +8.24 | `extended` | TECH_WATCH | 0.62 | no | not_looked_up |
| RKLB | 4 | +5.04 | +8.21 | `extended` | TECH_WATCH | 0.64 | no | not_looked_up |
| AUGO | 4 | +7.53 | +8.18 | `extended` | TECH_WATCH | 0.79 | no | not_looked_up |
| LITE | 4 | +8.05 | +7.97 | `held` | TECH_WATCH | 0.54 | no | not_looked_up |
| STX | 4 | +6.33 | +7.92 | `extended` | SOFT_A | 0.58 | no | not_looked_up |
| ACMR | 4 | +7.50 | +7.79 | `extended` | TECH_WATCH | 0.88 | no | not_looked_up |
| FCEL | 4 | +5.70 | +7.53 | `extended` | TECH_WATCH | 0.66 | no | not_looked_up |
| NXT | 4 | +5.04 | +7.52 | `extended` | B | 0.44 | no | not_looked_up |
| HUT | 4 | +5.98 | +7.43 | `extended` | B | 0.35 | no | not_looked_up |
| LASR | 4 | +4.20 | +7.41 | `extended` | B | 0.42 | no | not_looked_up |
| WULF | 4 | +6.56 | +7.38 | `extended` | TECH_WATCH | 0.52 | no | not_looked_up |

*365 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-27/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

