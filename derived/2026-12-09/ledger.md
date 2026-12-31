# Ledger — what every routine saw on 2026-12-09

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-09/{master,focus,tier-a}.csv`, `earnings/2026-12-09-reactions.md`, `us-eod/2026-12-09.csv`, `us-stocks-in-play/2026-12-09-candidates.csv`, `options-flow/2026-12-09.md` · **Built:** 2026-12-31 · **Covers:** 1314 name(s) any routine mentioned; 1038 seen by two or more · read-only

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
| `screen` | 896 | 68% |
| `earnings` | 49 | 4% |
| `eod` | 994 | 76% |
| `in_play` | 708 | 54% |
| `options_flow` | 42 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 49 | 1265 |
| `settled_change_pct` | 994 | 320 |
| `catalyst` | 49 | 1265 |
| `sector` | 1119 | 195 |
| `rvol` | 700 | 614 |
| `gap_verdict` | 681 | 633 |
| `options_own_history_ratio` | 32 | 1282 |
| `gap_outcome` | 49 | 1265 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1265 | the earnings scanner did not cover this name at all |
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
| CHWY | 5 | +10.70 | +28.18 | `extended` | A | 5.43 | yes | sourced |
| MOD | 5 | +24.00 | +22.72 | `held` | C | 9.79 | yes | not_looked_up |
| MSFT | 5 | -2.66 | -3.96 | `extended` | B | 0.97 | yes | not_looked_up |
| MBX | 4 | +30.67 | +63.87 | `extended` | A | 14.56 | no | not_looked_up |
| AVAV | 4 | +14.20 | +33.72 | `extended` | A | 7.10 | no | sourced |
| MAMA | 4 | -18.42 | -23.72 | `extended` | A | 17.65 | no | sourced |
| DNTH | 4 | +20.66 | +20.97 | `extended` | A | 3.00 | no | not_looked_up |
| NAVN | 4 | +12.52 | +17.71 | `extended` | TECH_WATCH | 3.60 | no | sourced |
| MARA | 4 | — | +16.26 | — | TECH_WATCH | 1.52 | yes | — |
| CIFR | 4 | — | +14.95 | — | TECH_WATCH | 1.16 | yes | — |
| NRIX | 4 | +9.57 | +14.40 | `extended` | TECH_WATCH | 1.26 | no | not_looked_up |
| RPD | 4 | -2.53 | -12.96 | `extended` | B | 0.93 | no | not_looked_up |
| MU | 4 | — | +11.14 | — | SOFT_A | 1.26 | yes | — |
| OPEN | 4 | — | +9.81 | — | TECH_WATCH | 1.05 | yes | — |
| FROG | 4 | -2.42 | -9.26 | `extended` | TECH_WATCH | 1.58 | no | not_looked_up |
| RIVN | 4 | — | -8.86 | — | TECH_WATCH | 2.16 | yes | — |
| MSTR | 4 | — | +8.85 | — | TECH_WATCH | 1.11 | yes | — |
| SNPS | 4 | +4.24 | +8.83 | `extended` | A | 2.22 | no | sourced |
| SAIL | 4 | -6.01 | -8.56 | `extended` | TECH_WATCH | 2.44 | no | sourced |
| RBRK | 4 | -2.50 | -8.51 | `extended` | B | 0.56 | no | not_looked_up |
| AMC | 4 | — | +8.13 | — | TECH_WATCH | 1.34 | yes | — |
| ASST | 4 | +6.34 | +7.68 | `extended` | TECH_WATCH | 1.47 | no | not_looked_up |
| BMNR | 4 | — | +7.47 | — | TECH_WATCH | 1.11 | yes | — |
| NET | 4 | -5.32 | -6.94 | `extended` | TECH_WATCH | 1.57 | no | not_looked_up |
| SMCI | 4 | — | +6.90 | — | B | 0.90 | yes | — |
| ATEN | 4 | -8.50 | -6.27 | `held` | TECH_WATCH | 1.33 | no | not_looked_up |
| FSLY | 4 | -2.85 | -5.61 | `extended` | TECH_WATCH | 1.14 | no | not_looked_up |
| PATH | 4 | — | -5.59 | — | B | 0.59 | yes | — |
| AAL | 4 | — | +5.03 | — | TECH_WATCH | 1.06 | yes | — |
| FTNT | 4 | -2.47 | -4.77 | `extended` | B | 0.87 | no | not_looked_up |
| CRWV | 4 | — | +4.68 | — | B | 0.71 | yes | — |
| S | 4 | -2.61 | -4.63 | `extended` | B | 0.56 | no | sourced |
| OC | 4 | +2.50 | +4.50 | `extended` | TECH_WATCH | 2.06 | no | not_looked_up |
| COHR | 4 | -2.24 | +4.47 | `reversed` | B | 0.57 | no | not_looked_up |
| ZS | 4 | -2.56 | -4.28 | `extended` | B | 0.32 | no | not_looked_up |
| TSLA | 4 | — | -4.28 | — | SOFT_A | 0.94 | yes | — |
| CRWD | 4 | -2.89 | -4.16 | `extended` | B | 0.42 | no | not_looked_up |
| AAON | 4 | +3.77 | +4.12 | `extended` | TECH_WATCH | 1.76 | no | not_looked_up |
| PLUG | 4 | — | -3.96 | — | B | 0.77 | yes | — |
| TENB | 4 | -2.57 | -3.86 | `extended` | B | 0.82 | no | not_looked_up |

*253 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-09/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

