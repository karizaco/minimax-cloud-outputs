# Ledger — what every routine saw on 2026-11-24

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-24/{master,focus,tier-a}.csv`, `earnings/2026-11-24-reactions.md`, `us-eod/2026-11-24.csv`, `us-stocks-in-play/2026-11-24-candidates.csv`, `options-flow/2026-11-24.md` · **Built:** 2026-12-09 · **Covers:** 2067 name(s) any routine mentioned; 1715 seen by two or more · read-only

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
>    - 136 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1378 | 67% |
| `earnings` | 159 | 8% |
| `eod` | 1614 | 78% |
| `in_play` | 1226 | 59% |
| `options_flow` | 37 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 159 | 1908 |
| `settled_change_pct` | 1612 | 455 |
| `catalyst` | 159 | 1908 |
| `sector` | 1812 | 255 |
| `rvol` | 1207 | 860 |
| `gap_verdict` | 1226 | 841 |
| `options_own_history_ratio` | 28 | 2039 |
| `gap_outcome` | 159 | 1908 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1908 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 136 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 23 | the scanner published a catalyst with a source |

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
| HPE | 5 | -11.22 | -16.53 | `extended` | A | 2.49 | yes | sourced |
| CRWV | 5 | -4.57 | -11.90 | `extended` | B | 0.69 | yes | not_looked_up |
| APLD | 5 | -4.34 | -11.58 | `extended` | TECH_WATCH | 1.26 | yes | not_looked_up |
| CIFR | 5 | -3.39 | -11.29 | `extended` | TECH_WATCH | 1.04 | yes | not_looked_up |
| MU | 5 | -5.92 | -11.15 | `extended` | SOFT_A | 1.08 | yes | not_looked_up |
| AMD | 5 | -3.70 | -8.84 | `extended` | B | 0.91 | yes | not_looked_up |
| SMCI | 5 | -3.91 | -7.42 | `extended` | B | 0.72 | yes | not_looked_up |
| NVDA | 5 | -4.57 | -7.33 | `extended` | SOFT_A | 0.78 | yes | sourced |
| FLNC | 5 | +16.84 | +6.32 | `faded` | A | 5.34 | yes | sourced |
| MARA | 5 | -3.92 | -3.10 | `held` | TECH_WATCH | 1.05 | yes | not_looked_up |
| AVGO | 5 | -3.14 | -3.00 | `held` | B | 0.85 | yes | not_looked_up |
| EMBC | 4 | +13.14 | +38.56 | `extended` | A | 8.43 | no | sourced |
| AMTM | 4 | +6.54 | +20.27 | `extended` | A | 5.77 | no | sourced |
| ANF | 4 | +11.93 | +19.73 | `extended` | A | 3.97 | no | sourced |
| KSS | 4 | +8.73 | +19.29 | `extended` | A | 2.62 | no | sourced |
| ENTG | 4 | -4.65 | -18.51 | `extended` | TECH_WATCH | 1.24 | no | not_looked_up |
| ADI | 4 | -9.44 | -17.37 | `extended` | A | 2.52 | no | sourced |
| AXTI | 4 | -5.60 | -17.15 | `extended` | B | 0.97 | no | not_looked_up |
| SMTC | 4 | -11.84 | -17.00 | `extended` | A | 2.18 | no | sourced |
| MXL | 4 | -6.24 | -16.26 | `extended` | TECH_WATCH | 1.05 | no | not_looked_up |
| KYMR | 4 | +5.41 | +15.63 | `extended` | A | 4.12 | no | not_looked_up |
| MTSI | 4 | -4.31 | -14.48 | `extended` | TECH_WATCH | 1.44 | no | not_looked_up |
| DKS | 4 | +17.50 | +14.44 | `held` | A | 3.01 | no | sourced |
| INSM | 4 | +14.59 | +14.08 | `held` | C | 19.14 | no | not_looked_up |
| ALAB | 4 | -4.61 | -13.73 | `extended` | TECH_WATCH | 1.27 | no | not_looked_up |
| SITM | 4 | -4.98 | -12.97 | `extended` | TECH_WATCH | 1.15 | no | not_looked_up |
| CRDO | 4 | -4.79 | -12.90 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| TTMI | 4 | -4.39 | -12.79 | `extended` | B | 0.90 | no | not_looked_up |
| AEHR | 4 | -5.44 | -12.68 | `extended` | B | 0.76 | no | not_looked_up |
| DIOD | 4 | -4.92 | -12.17 | `extended` | TECH_WATCH | 1.25 | no | not_looked_up |
| XE | 4 | -2.32 | -11.94 | `extended` | TECH_WATCH | 1.00 | no | not_looked_up |
| WOLF | 4 | -5.03 | -11.83 | `extended` | TECH_WATCH | 1.50 | no | not_looked_up |
| SNDK | 4 | — | -11.60 | — | B | 0.83 | yes | — |
| LSCC | 4 | -4.21 | -11.58 | `extended` | B | 0.79 | no | not_looked_up |
| NVTS | 4 | -5.18 | -11.32 | `extended` | B | 1.00 | no | not_looked_up |
| PENG | 4 | -4.73 | -11.29 | `extended` | TECH_WATCH | 1.06 | no | not_looked_up |
| TXN | 4 | -4.18 | -10.75 | `extended` | TECH_WATCH | 1.68 | no | not_looked_up |
| DLTR | 4 | +7.48 | +10.71 | `extended` | A | 2.88 | no | sourced |
| VICR | 4 | -6.36 | -10.56 | `extended` | TECH_WATCH | 1.17 | no | not_looked_up |
| MPWR | 4 | -2.94 | -10.49 | `extended` | TECH_WATCH | 1.28 | no | not_looked_up |

*462 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-24/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

