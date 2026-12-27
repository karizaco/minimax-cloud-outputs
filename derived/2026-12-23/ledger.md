# Ledger — what every routine saw on 2026-12-23

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-23/{master,focus,tier-a}.csv`, `earnings/2026-12-23-reactions.md`, `us-eod/2026-12-23.csv`, `us-stocks-in-play/2026-12-23-candidates.csv`, `options-flow/2026-12-23.md` · **Built:** 2026-12-27 · **Covers:** 1048 name(s) any routine mentioned; 822 seen by two or more · read-only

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
>    - 26 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 754 | 72% |
| `earnings` | 26 | 2% |
| `eod` | 798 | 76% |
| `in_play` | 425 | 41% |
| `options_flow` | 40 | 4% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 26 | 1022 |
| `settled_change_pct` | 796 | 252 |
| `catalyst` | 26 | 1022 |
| `sector` | 910 | 138 |
| `rvol` | 425 | 623 |
| `gap_verdict` | 425 | 623 |
| `options_own_history_ratio` | 33 | 1015 |
| `gap_outcome` | 26 | 1022 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1022 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 26 | the scanner states the lookup was outside its per-run budget |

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
| ANT | 5 | +2.33 | +10.88 | `extended` | SOFT_A | 0.80 | yes | not_looked_up |
| UUUU | 5 | +5.58 | +7.55 | `extended` | A | 3.06 | yes | not_looked_up |
| USAR | 5 | +7.88 | +4.30 | `held` | A | 4.86 | yes | not_looked_up |
| MP | 5 | +6.77 | -1.84 | `reversed` | A | 4.48 | yes | not_looked_up |
| MDXG | 4 | +5.48 | +19.86 | `extended` | TECH_WATCH | 2.40 | no | not_looked_up |
| EOSE | 4 | — | +12.21 | — | TECH_WATCH | 1.22 | yes | — |
| NUAI | 4 | +20.96 | +11.94 | `held` | A | 3.60 | no | not_looked_up |
| APLD | 4 | — | +8.43 | — | B | 0.81 | yes | — |
| VERA | 4 | +2.47 | +7.63 | `extended` | B | 0.88 | no | not_looked_up |
| CRWV | 4 | — | +6.64 | — | B | 0.71 | yes | — |
| WULF | 4 | — | +5.64 | — | B | 0.78 | yes | — |
| SMCI | 4 | — | +5.47 | — | B | 0.70 | yes | — |
| NVDA | 4 | — | +4.37 | — | B | 0.67 | yes | — |
| KOD | 4 | +3.44 | +3.63 | `held` | B | 0.62 | no | not_looked_up |
| SPCX | 4 | — | +2.99 | — | B | 0.74 | yes | — |
| ONDS | 4 | — | -0.21 | — | B | 0.83 | yes | — |
| CRML | 4 | +16.63 | — | `no_close` | A | 7.70 | yes | not_looked_up |
| FRMI | 3 | — | +19.79 | — | B | 0.94 | no | — |
| ALOY | 3 | +10.40 | +18.48 | `extended` | TECH_WATCH | 2.93 | no | not_looked_up |
| PSIX | 3 | — | +13.30 | — | TECH_WATCH | 1.92 | no | — |
| DJT | 3 | — | -12.40 | — | TECH_WATCH | 3.21 | yes | — |
| HUBG | 3 | -12.37 | -11.59 | `held` | TECH_WATCH | 5.15 | no | not_looked_up |
| TECX | 3 | — | +11.38 | — | TECH_WATCH | 1.67 | no | — |
| UAMY | 3 | — | -9.09 | — | TECH_WATCH | 2.84 | yes | — |
| REA | 3 | — | +9.04 | — | TECH_WATCH | 2.12 | no | — |
| ELMT | 3 | — | +9.02 | — | TECH_WATCH | 1.80 | no | — |
| NNE | 3 | — | +8.73 | — | B | 0.85 | no | — |
| IAM | 3 | — | +8.70 | — | B | 0.68 | no | — |
| BAND | 3 | — | -8.62 | — | TECH_WATCH | 1.22 | no | — |
| IA | 3 | — | -8.56 | — | TECH_WATCH | 2.03 | no | — |
| BHF | 3 | — | +8.29 | — | TECH_WATCH | 1.06 | no | — |
| AGLT | 3 | — | -8.09 | — | TECH_WATCH | 1.46 | no | — |
| CBIO | 3 | — | -7.90 | — | TECH_WATCH | 1.24 | no | — |
| ERAS | 3 | — | +7.74 | — | B | 0.45 | no | — |
| AVEX | 3 | — | -7.58 | — | B | 0.58 | no | — |
| WING | 3 | — | +7.17 | — | TECH_WATCH | 1.03 | no | — |
| BRVE | 3 | — | -7.05 | — | B | 0.33 | no | — |
| POWI | 3 | — | +6.96 | — | TECH_WATCH | 1.11 | no | — |
| HYMC | 3 | — | +6.82 | — | B | 0.74 | no | — |
| XRX | 3 | — | -6.80 | — | TECH_WATCH | 1.82 | yes | — |

*112 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-23/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

