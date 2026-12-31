# Ledger — what every routine saw on 2026-12-30

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-30/{master,focus,tier-a}.csv`, `earnings/2026-12-30-reactions.md`, `us-eod/2026-12-30.csv`, `us-stocks-in-play/2026-12-30-candidates.csv`, `options-flow/2026-12-30.md` · **Built:** 2026-12-31 · **Covers:** 1017 name(s) any routine mentioned; 815 seen by two or more · read-only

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
>    - 23 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 578 | 57% |
| `earnings` | 24 | 2% |
| `eod` | 788 | 77% |
| `in_play` | 573 | 56% |
| `options_flow` | 44 | 4% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 24 | 993 |
| `settled_change_pct` | 788 | 229 |
| `catalyst` | 24 | 993 |
| `sector` | 882 | 135 |
| `rvol` | 573 | 444 |
| `gap_verdict` | 573 | 444 |
| `options_own_history_ratio` | 35 | 982 |
| `gap_outcome` | 24 | 993 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 993 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 23 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 1 | the scanner published a catalyst with a source |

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
| S | 5 | +3.77 | +7.74 | `extended` | A | 3.22 | yes | not_looked_up |
| IONQ | 5 | +2.81 | +5.83 | `extended` | A | 2.12 | yes | not_looked_up |
| BMNR | 5 | +3.06 | -1.57 | `reversed` | C | 0.85 | yes | not_looked_up |
| RBRK | 4 | +3.43 | +10.17 | `extended` | SOFT_A | 1.84 | no | not_looked_up |
| USAR | 4 | — | -8.43 | — | SOFT_A | 0.96 | yes | — |
| WULF | 4 | — | -7.73 | — | TECH_WATCH | 1.22 | yes | — |
| SHAZ | 4 | +9.44 | -6.95 | `reversed` | SOFT_A | 1.98 | no | not_looked_up |
| SKYD | 4 | — | -6.34 | — | B | 0.79 | yes | — |
| EOSE | 4 | — | -6.18 | — | B | 0.99 | yes | — |
| SNAP | 4 | — | +5.74 | — | TECH_WATCH | 1.22 | yes | — |
| MARA | 4 | — | -5.70 | — | B | 0.83 | yes | — |
| RPD | 4 | +4.66 | +5.01 | `extended` | TECH_WATCH | 1.02 | no | not_looked_up |
| NET | 4 | +2.48 | +4.91 | `extended` | B | 0.93 | no | not_looked_up |
| OKTA | 4 | +3.76 | +4.78 | `extended` | TECH_WATCH | 2.28 | no | not_looked_up |
| CRWV | 4 | — | -4.68 | — | B | 0.70 | yes | — |
| BCO | 4 | +2.54 | -4.41 | `reversed` | B | 0.90 | no | not_looked_up |
| CDE | 4 | — | -3.70 | — | B | 0.93 | yes | — |
| CRWD | 4 | +3.32 | +3.42 | `held` | TECH_WATCH | 1.15 | no | not_looked_up |
| FROG | 4 | +2.42 | +3.32 | `extended` | B | 0.90 | no | not_looked_up |
| FTNT | 4 | +2.88 | +3.27 | `extended` | B | 0.93 | no | not_looked_up |
| PANW | 4 | +3.07 | +2.99 | `held` | TECH_WATCH | 1.13 | no | not_looked_up |
| AKAM | 4 | +3.89 | +2.71 | `held` | C | 1.20 | no | not_looked_up |
| ANT | 4 | +2.20 | +2.06 | `held` | master | — | yes | not_looked_up |
| CRML | 4 | +5.74 | — | `no_close` | SOFT_A | 1.81 | yes | not_looked_up |
| CYPH | 3 | +11.09 | +24.30 | `extended` | SOFT_A | 1.75 | no | not_looked_up |
| SES | 3 | — | -22.80 | — | SOFT_A | 2.00 | no | — |
| NUAI | 3 | — | -16.51 | — | TECH_WATCH | 1.17 | no | — |
| FRMI | 3 | — | -16.35 | — | SOFT_A | 2.42 | yes | — |
| AVPT | 3 | — | +13.49 | — | A | 3.52 | no | — |
| DJT | 3 | — | -11.20 | — | TECH_WATCH | 1.39 | yes | — |
| XRX | 3 | — | -10.46 | — | SOFT_A | 1.14 | yes | — |
| AGLT | 3 | — | -9.59 | — | TECH_WATCH | 1.03 | no | — |
| XRPN | 3 | — | +8.80 | — | TECH_WATCH | 1.18 | no | — |
| UAMY | 3 | — | -8.50 | — | B | 0.73 | no | — |
| NTSK | 3 | — | +8.17 | — | SOFT_A | 1.17 | no | — |
| PLAY | 3 | — | +7.44 | — | TECH_WATCH | 1.00 | no | — |
| OSPN | 3 | — | +7.36 | — | TECH_WATCH | 1.81 | no | — |
| HUT | 3 | — | -7.18 | — | TECH_WATCH | 1.09 | no | — |
| CLSK | 3 | — | -7.06 | — | B | 0.96 | no | — |
| FSLY | 3 | — | +6.70 | — | TECH_WATCH | 1.37 | no | — |

*108 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-30/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

