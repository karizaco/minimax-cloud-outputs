# Ledger — what every routine saw on 2026-12-08

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-08/{master,focus,tier-a}.csv`, `earnings/2026-12-08-reactions.md`, `us-eod/2026-12-08.csv`, `us-stocks-in-play/2026-12-08-candidates.csv`, `options-flow/2026-12-08.md` · **Built:** 2026-12-09 · **Covers:** 1327 name(s) any routine mentioned; 1070 seen by two or more · read-only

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
>    - 66 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 902 | 68% |
| `earnings` | 72 | 5% |
| `eod` | 1029 | 78% |
| `in_play` | 650 | 49% |
| `options_flow` | 38 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 72 | 1255 |
| `settled_change_pct` | 1028 | 299 |
| `catalyst` | 72 | 1255 |
| `sector` | 1155 | 172 |
| `rvol` | 643 | 684 |
| `gap_verdict` | 650 | 677 |
| `options_own_history_ratio` | 29 | 1298 |
| `gap_outcome` | 72 | 1255 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1255 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 66 | the scanner states the lookup was outside its per-run budget |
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
| COGT | 4 | -30.86 | -31.93 | `extended` | A | 5.62 | no | not_looked_up |
| USNA | 4 | +20.92 | +13.73 | `held` | A | 9.53 | no | not_looked_up |
| SAIL | 4 | — | +10.98 | — | A | 3.79 | yes | — |
| FTNT | 4 | +2.00 | +9.62 | `extended` | TECH_WATCH | 1.60 | no | not_looked_up |
| RBRK | 4 | +2.07 | +8.51 | `extended` | B | 0.66 | no | not_looked_up |
| CMCSA | 4 | — | +8.50 | — | SOFT_A | 1.79 | yes | — |
| MOD | 4 | +4.70 | +8.36 | `extended` | TECH_WATCH | 1.95 | no | not_looked_up |
| BHVN | 4 | +3.52 | -6.66 | `reversed` | TECH_WATCH | 1.49 | no | not_looked_up |
| AAON | 4 | +2.55 | +6.10 | `extended` | TECH_WATCH | 1.41 | no | not_looked_up |
| CSCO | 4 | — | +5.69 | — | SOFT_A | 1.33 | yes | — |
| AEHR | 4 | +2.40 | -5.69 | `reversed` | TECH_WATCH | 1.31 | no | not_looked_up |
| SPCX | 4 | — | +5.38 | — | B | 0.89 | yes | — |
| ZBIO | 4 | +5.33 | +4.76 | `held` | TECH_WATCH | 1.13 | no | not_looked_up |
| CRDO | 4 | +2.33 | -4.24 | `reversed` | B | 0.81 | no | sourced |
| MSFT | 4 | — | +3.95 | — | B | 0.95 | yes | — |
| NVTS | 4 | +3.03 | -3.93 | `reversed` | B | 0.61 | no | not_looked_up |
| WOLF | 4 | +2.74 | -3.37 | `reversed` | B | 0.37 | no | not_looked_up |
| MEI | 4 | +8.13 | +3.35 | `faded` | TECH_WATCH | 1.61 | no | not_looked_up |
| BE | 4 | +3.04 | -3.33 | `reversed` | B | 0.59 | no | not_looked_up |
| BAH | 4 | +2.06 | +3.31 | `extended` | TECH_WATCH | 2.07 | no | not_looked_up |
| SMCI | 4 | — | -3.17 | — | TECH_WATCH | 1.28 | yes | — |
| SITM | 4 | +3.19 | +2.77 | `held` | B | 0.52 | no | not_looked_up |
| BKV | 4 | +15.12 | +2.71 | `faded` | A | 3.99 | no | not_looked_up |
| KRMN | 4 | +2.38 | +2.59 | `held` | B | 0.66 | no | not_looked_up |
| CRWV | 4 | +2.70 | -0.82 | `reversed` | master | — | yes | not_looked_up |
| T | 4 | -4.00 | -0.48 | `faded` | SOFT_A | 1.47 | no | not_looked_up |
| GLXY | 4 | +5.45 | -0.10 | `faded` | B | 0.91 | no | not_looked_up |
| IMUX | 3 | — | -85.99 | — | A | 54.42 | yes | — |
| SENS | 3 | — | +26.92 | — | TECH_WATCH | 3.60 | no | — |
| FRHC | 3 | — | +22.15 | — | SOFT_A | 1.91 | no | — |
| EXFY | 3 | — | +17.07 | — | TECH_WATCH | 1.70 | no | — |
| ASPI | 3 | — | +14.46 | — | TECH_WATCH | 1.08 | no | — |
| UNFI | 3 | — | +14.18 | — | A | 2.06 | no | — |
| YEXT | 3 | — | +14.12 | — | A | 3.97 | no | — |
| WLY | 3 | — | +13.34 | — | TECH_WATCH | 1.79 | no | — |
| LUMN | 3 | — | +13.13 | — | TECH_WATCH | 1.41 | no | — |
| CHTR | 3 | — | +11.43 | — | SOFT_A | 1.58 | no | — |
| APP | 3 | — | +11.25 | — | SOFT_A | 2.22 | no | — |
| CWH | 3 | — | -11.11 | — | TECH_WATCH | 1.01 | no | — |
| RPD | 3 | — | +10.69 | — | TECH_WATCH | 1.77 | no | — |

*227 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-08/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

