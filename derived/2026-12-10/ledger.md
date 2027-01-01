# Ledger — what every routine saw on 2026-12-10

**Source:** derived join over 4 artifact(s): `daily-screens/2026-12-10/{master,focus,tier-a}.csv`, `earnings/2026-12-10-reactions.md`, `us-eod/2026-12-10.csv`, `options-flow/2026-12-10.md` · **Built:** 2027-01-01 · **Covers:** 754 name(s) any routine mentioned; 630 seen by two or more · read-only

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
>    - No in-play candidate file for this date, so no RVol or gap verdict is available.
>    - 60 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 743 | 99% |
| `earnings` | 66 | 9% |
| `eod` | 615 | 82% |
| `in_play` | 0 | 0% |
| `options_flow` | 39 | 5% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 66 | 688 |
| `settled_change_pct` | 615 | 139 |
| `catalyst` | 66 | 688 |
| `sector` | 718 | 36 |
| `rvol` | 0 | 754 |
| `gap_verdict` | 0 | 754 |
| `options_own_history_ratio` | 31 | 723 |
| `gap_outcome` | 66 | 688 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 688 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 60 | the scanner states the lookup was outside its per-run budget |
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
| MSTR | 4 | -3.50 | -8.33 | `extended` | master | — | yes | not_looked_up |
| INTC | 4 | -2.58 | -7.44 | `extended` | master | — | yes | not_looked_up |
| CRWV | 4 | -2.96 | -6.45 | `extended` | master | — | yes | not_looked_up |
| CIFR | 4 | -2.65 | -2.51 | `held` | master,focus | — | yes | not_looked_up |
| ANT | 4 | +2.15 | -2.19 | `reversed` | master | — | yes | not_looked_up |
| AVGO | 4 | +2.17 | +1.83 | `held` | master | — | yes | sourced |
| MEI | 3 | -29.89 | -57.44 | `extended` | master | — | no | sourced |
| VNDA | 3 | +39.11 | +31.07 | `held` | master | — | no | not_looked_up |
| COTY | 3 | -7.37 | -16.94 | `extended` | master | — | no | not_looked_up |
| GLUE | 3 | +6.93 | +15.23 | `extended` | master | — | no | not_looked_up |
| CIEN | 3 | -7.00 | -11.68 | `extended` | master | — | no | sourced |
| ASST | 3 | -4.94 | -11.22 | `extended` | master | — | no | not_looked_up |
| PPTA | 3 | -2.38 | -10.57 | `extended` | master | — | no | not_looked_up |
| SYM | 3 | -5.06 | -10.20 | `extended` | master | — | no | not_looked_up |
| HYMC | 3 | -3.29 | -9.82 | `extended` | master | — | no | not_looked_up |
| SMR | 3 | — | -9.45 | — | master | — | yes | — |
| WULF | 3 | -2.26 | -9.19 | `extended` | master | — | no | not_looked_up |
| AMAT | 3 | -2.39 | -8.96 | `extended` | master | — | no | not_looked_up |
| FIG | 3 | -3.23 | -8.90 | `extended` | master | — | no | not_looked_up |
| SNDK | 3 | -2.45 | -8.65 | `extended` | master | — | no | not_looked_up |
| FLNC | 3 | -2.10 | -8.21 | `extended` | master | — | no | not_looked_up |
| AUGO | 3 | -5.62 | -8.00 | `extended` | master | — | no | not_looked_up |
| MARA | 3 | -3.08 | -7.90 | `extended` | master,focus | — | no | not_looked_up |
| SKYD | 3 | — | +7.76 | — | master | — | yes | — |
| UCTT | 3 | -2.33 | -7.71 | `extended` | master | — | no | not_looked_up |
| LRCX | 3 | -2.28 | -7.25 | `extended` | master | — | no | not_looked_up |
| BMNR | 3 | -2.54 | -7.19 | `extended` | master | — | no | not_looked_up |
| AMD | 3 | -2.36 | -7.08 | `extended` | master | — | no | not_looked_up |
| AUR | 3 | — | -6.95 | — | master | — | yes | — |
| HOOD | 3 | -2.25 | -6.94 | `extended` | master | — | no | not_looked_up |
| GLW | 3 | -2.28 | -6.91 | `extended` | master | — | no | not_looked_up |
| AAOI | 3 | -2.76 | -6.86 | `extended` | master | — | no | not_looked_up |
| COIN | 3 | -2.45 | -6.42 | `extended` | master | — | no | not_looked_up |
| TTMI | 3 | -2.02 | -6.33 | `extended` | master | — | no | not_looked_up |
| SMCI | 3 | — | -6.33 | — | master | — | yes | — |
| STX | 3 | -2.14 | -6.26 | `extended` | master | — | no | not_looked_up |
| AMC | 3 | — | +6.20 | — | master | — | yes | — |
| CORZ | 3 | -2.87 | -6.17 | `extended` | master | — | no | not_looked_up |
| OXM | 3 | -18.12 | +6.14 | `reversed` | master | — | no | sourced |
| WDC | 3 | -2.23 | -5.93 | `extended` | master | — | no | not_looked_up |

*33 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-10/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

