# Ledger — what every routine saw on 2026-12-01

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-01/{master,focus,tier-a}.csv`, `earnings/2026-12-01-reactions.md`, `us-eod/2026-12-01.csv`, `us-stocks-in-play/2026-12-01-candidates.csv`, `options-flow/2026-12-01.md` · **Built:** 2026-12-08 · **Covers:** 1612 name(s) any routine mentioned; 1297 seen by two or more · read-only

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
>    - 152 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1036 | 64% |
| `earnings` | 158 | 10% |
| `eod` | 1221 | 76% |
| `in_play` | 1063 | 66% |
| `options_flow` | 36 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 158 | 1454 |
| `settled_change_pct` | 1220 | 392 |
| `catalyst` | 158 | 1454 |
| `sector` | 1375 | 237 |
| `rvol` | 1063 | 549 |
| `gap_verdict` | 1063 | 549 |
| `options_own_history_ratio` | 28 | 1584 |
| `gap_outcome` | 158 | 1454 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1454 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 152 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 6 | the scanner published a catalyst with a source |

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
| BE | 5 | +9.32 | +18.08 | `extended` | A | 2.23 | yes | not_looked_up |
| APLD | 5 | +4.77 | +10.16 | `extended` | TECH_WATCH | 1.17 | yes | not_looked_up |
| WULF | 5 | +4.28 | +7.05 | `extended` | TECH_WATCH | 1.04 | yes | not_looked_up |
| MARA | 5 | +6.07 | +6.93 | `extended` | TECH_WATCH | 1.05 | yes | not_looked_up |
| CRWV | 5 | +2.48 | +6.40 | `extended` | B | 0.74 | yes | not_looked_up |
| MRVL | 5 | +4.36 | +6.07 | `extended` | TECH_WATCH | 1.48 | yes | sourced |
| MU | 5 | +2.51 | +5.95 | `extended` | B | 0.87 | yes | not_looked_up |
| BMNR | 5 | +7.58 | +5.65 | `held` | B | 0.93 | yes | not_looked_up |
| INTC | 5 | +2.47 | +5.64 | `extended` | B | 0.76 | yes | not_looked_up |
| NVDA | 5 | +4.08 | +2.69 | `held` | B | 0.54 | yes | not_looked_up |
| ABTC | 4 | +8.93 | +44.67 | `extended` | A | 7.12 | no | not_looked_up |
| FCEL | 4 | +7.78 | +24.04 | `extended` | TECH_WATCH | 2.45 | no | not_looked_up |
| PCVX | 4 | -7.36 | -23.12 | `extended` | A | 12.23 | no | not_looked_up |
| SHAZ | 4 | +5.50 | +20.21 | `extended` | TECH_WATCH | 1.25 | no | not_looked_up |
| CBRS | 4 | +21.56 | +17.32 | `held` | A | 2.72 | no | not_looked_up |
| EROC | 4 | +7.82 | +17.14 | `extended` | TECH_WATCH | 1.33 | no | not_looked_up |
| AEHR | 4 | +11.31 | +16.55 | `extended` | SOFT_A | 1.35 | no | not_looked_up |
| HUT | 4 | +9.41 | +15.21 | `extended` | SOFT_A | 1.28 | no | not_looked_up |
| SMMT | 4 | -2.86 | +15.04 | `reversed` | TECH_WATCH | 1.68 | no | not_looked_up |
| RBRK | 4 | -16.77 | -13.54 | `held` | A | 4.08 | no | sourced |
| WOLF | 4 | +3.36 | +13.11 | `extended` | B | 0.84 | no | not_looked_up |
| WYFI | 4 | +6.77 | +12.63 | `extended` | TECH_WATCH | 1.28 | no | not_looked_up |
| OUST | 4 | +4.03 | +11.85 | `extended` | TECH_WATCH | 1.22 | no | not_looked_up |
| FPS | 4 | +5.82 | +11.63 | `extended` | TECH_WATCH | 1.14 | no | not_looked_up |
| AMPX | 4 | +3.42 | +11.40 | `extended` | TECH_WATCH | 1.03 | no | not_looked_up |
| RGTI | 4 | +3.70 | +11.34 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| KEEL | 4 | — | +11.18 | — | TECH_WATCH | 1.35 | yes | — |
| POWL | 4 | +3.48 | +10.87 | `extended` | B | 0.80 | no | not_looked_up |
| INFQ | 4 | +15.80 | +10.71 | `held` | SOFT_A | 1.68 | no | not_looked_up |
| COHR | 4 | +4.44 | +9.56 | `extended` | B | 0.91 | no | not_looked_up |
| PWR | 4 | +2.64 | +9.46 | `extended` | B | 0.80 | no | not_looked_up |
| SANM | 4 | +3.40 | +9.44 | `extended` | B | 0.92 | no | not_looked_up |
| TTMI | 4 | +4.58 | +9.01 | `extended` | B | 0.69 | no | not_looked_up |
| GLW | 4 | +3.70 | +8.84 | `extended` | B | 0.93 | no | not_looked_up |
| DOCN | 4 | +3.49 | +8.79 | `extended` | B | 0.88 | no | not_looked_up |
| XE | 4 | +4.05 | +8.79 | `extended` | B | 0.93 | no | not_looked_up |
| CIFR | 4 | +6.33 | +8.70 | `extended` | TECH_WATCH | 1.39 | no | not_looked_up |
| DIOD | 4 | +2.67 | +8.49 | `extended` | TECH_WATCH | 1.17 | no | not_looked_up |
| AMD | 4 | +3.14 | +8.39 | `extended` | B | 0.63 | no | not_looked_up |
| QBTS | 4 | +4.19 | +8.37 | `extended` | TECH_WATCH | 1.06 | no | not_looked_up |

*440 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-01/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

