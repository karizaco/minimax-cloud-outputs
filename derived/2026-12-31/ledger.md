# Ledger — what every routine saw on 2026-12-31

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-31/{master,focus,tier-a}.csv`, `earnings/2026-12-31-reactions.md`, `us-eod/2026-12-31.csv`, `us-stocks-in-play/2026-12-31-candidates.csv`, `options-flow/2026-12-31.md` · **Built:** 2027-01-02 · **Covers:** 897 name(s) any routine mentioned; 688 seen by two or more · read-only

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
>    - 55 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 506 | 56% |
| `earnings` | 58 | 6% |
| `eod` | 661 | 74% |
| `in_play` | 478 | 53% |
| `options_flow` | 39 | 4% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 58 | 839 |
| `settled_change_pct` | 661 | 236 |
| `catalyst` | 58 | 839 |
| `sector` | 761 | 136 |
| `rvol` | 478 | 419 |
| `gap_verdict` | 478 | 419 |
| `options_own_history_ratio` | 33 | 864 |
| `gap_outcome` | 58 | 839 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 839 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 55 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 3 | the scanner published a catalyst with a source |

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
| CDE | 5 | +3.66 | +3.30 | `held` | TECH_WATCH | 1.03 | yes | not_looked_up |
| HL | 5 | +4.08 | +2.90 | `held` | C | 1.15 | yes | not_looked_up |
| MSTR | 5 | +6.14 | +2.69 | `faded` | C | 1.19 | yes | not_looked_up |
| IE | 4 | +15.72 | +16.67 | `extended` | A | 2.65 | no | sourced |
| JBLU | 4 | — | -13.13 | — | A | 2.13 | yes | — |
| FCX | 4 | +11.73 | +12.53 | `extended` | A | 3.62 | no | not_looked_up |
| XRX | 4 | — | -12.41 | — | B | 0.50 | yes | — |
| ULCC | 4 | -3.58 | -10.29 | `extended` | SOFT_A | 1.37 | no | not_looked_up |
| WOLF | 4 | -2.36 | -6.35 | `extended` | B | 0.52 | no | not_looked_up |
| ANT | 4 | — | -5.67 | — | B | 0.58 | yes | — |
| AXTI | 4 | -2.14 | -5.14 | `extended` | B | 0.90 | no | not_looked_up |
| NCLH | 4 | -2.45 | -5.06 | `extended` | B | 0.97 | no | not_looked_up |
| SCCO | 4 | +6.99 | +4.51 | `held` | TECH_WATCH | 1.48 | no | not_looked_up |
| LBRT | 4 | +2.95 | -4.44 | `reversed` | TECH_WATCH | 1.69 | no | not_looked_up |
| IONQ | 4 | — | -4.22 | — | TECH_WATCH | 1.35 | yes | — |
| CRWV | 4 | — | -4.18 | — | B | 0.54 | yes | — |
| SNAP | 4 | — | -4.07 | — | TECH_WATCH | 1.17 | yes | — |
| PURR | 4 | +6.80 | +4.05 | `held` | B | 0.99 | no | not_looked_up |
| CCL | 4 | -2.45 | -4.00 | `extended` | B | 0.62 | no | not_looked_up |
| NLY | 4 | -4.67 | -3.77 | `held` | TECH_WATCH | 1.14 | no | not_looked_up |
| AAL | 4 | -2.43 | -3.72 | `extended` | TECH_WATCH | 1.25 | no | not_looked_up |
| CIFR | 4 | — | -2.96 | — | B | 0.84 | yes | — |
| CBRS | 4 | -2.35 | -2.63 | `extended` | B | 0.63 | no | not_looked_up |
| RITM | 4 | -3.31 | -2.24 | `held` | C | 1.00 | no | not_looked_up |
| RBRK | 4 | +3.18 | +2.07 | `held` | C | 1.69 | no | not_looked_up |
| BMNR | 4 | +5.18 | +1.27 | `faded` | C | 0.95 | no | not_looked_up |
| COIN | 4 | +3.71 | +1.24 | `faded` | C | 0.93 | no | not_looked_up |
| ASST | 4 | +5.73 | +1.01 | `faded` | C | 0.79 | no | not_looked_up |
| INDI | 3 | — | +10.19 | — | TECH_WATCH | 1.49 | no | — |
| XXI | 3 | +6.10 | +8.78 | `extended` | B | 0.87 | no | not_looked_up |
| FRMI | 3 | — | -8.33 | — | SOFT_A | 1.15 | yes | — |
| LYCA | 3 | — | -7.99 | — | SOFT_A | 0.65 | no | — |
| SLS | 3 | — | +7.45 | — | SOFT_A | 1.31 | no | — |
| IIPR | 3 | -4.77 | -7.42 | `extended` | TECH_WATCH | 1.37 | no | not_looked_up |
| NRP | 3 | — | +7.27 | — | A | 2.40 | no | — |
| AOMC | 3 | — | +7.21 | — | TECH_WATCH | 1.33 | no | — |
| ALK | 3 | -3.08 | -6.65 | `extended` | TECH_WATCH | 1.51 | no | not_looked_up |
| HUN | 3 | — | +6.59 | — | SOFT_A | 0.79 | no | — |
| CTY | 3 | — | -6.38 | — | TECH_WATCH | 1.23 | no | — |
| JACK | 3 | — | -6.20 | — | B | 0.95 | no | — |

*86 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-31/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

