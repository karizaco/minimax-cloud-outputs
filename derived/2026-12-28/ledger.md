# Ledger — what every routine saw on 2026-12-28

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-28/{master,focus,tier-a}.csv`, `earnings/2026-12-28-reactions.md`, `us-eod/2026-12-28.csv`, `us-stocks-in-play/2026-12-28-candidates.csv`, `options-flow/2026-12-28.md` · **Built:** 2026-12-30 · **Covers:** 784 name(s) any routine mentioned; 652 seen by two or more · read-only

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
>    - 61 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 569 | 73% |
| `earnings` | 61 | 8% |
| `eod` | 621 | 79% |
| `in_play` | 306 | 39% |
| `options_flow` | 36 | 5% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 61 | 723 |
| `settled_change_pct` | 621 | 163 |
| `catalyst` | 61 | 723 |
| `sector` | 718 | 66 |
| `rvol` | 300 | 484 |
| `gap_verdict` | 306 | 478 |
| `options_own_history_ratio` | 29 | 755 |
| `gap_outcome` | 61 | 723 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 723 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 61 | the scanner states the lookup was outside its per-run budget |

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
| UUUU | 5 | +6.52 | +5.78 | `held` | TECH_WATCH | 1.36 | yes | not_looked_up |
| MSTR | 5 | -4.37 | -3.49 | `held` | B | 0.74 | yes | not_looked_up |
| BMNR | 5 | -4.09 | -2.99 | `held` | B | 0.60 | yes | not_looked_up |
| MP | 5 | +4.64 | +1.27 | `faded` | C | 1.89 | yes | not_looked_up |
| SNDK | 5 | -4.36 | +0.27 | `faded` | C | 0.76 | yes | not_looked_up |
| ATER | 4 | -5.24 | -41.27 | `extended` | TECH_WATCH | 1.41 | no | not_looked_up |
| XRX | 4 | — | +35.11 | — | A | 2.68 | yes | — |
| UAMY | 4 | +6.93 | +13.87 | `extended` | TECH_WATCH | 1.37 | no | not_looked_up |
| USAR | 4 | +9.11 | +13.13 | `extended` | A | 2.85 | no | not_looked_up |
| AGLT | 4 | -4.12 | -11.20 | `extended` | SOFT_A | 0.82 | no | not_looked_up |
| MRNA | 4 | -2.72 | -6.42 | `extended` | SOFT_A | 0.74 | no | not_looked_up |
| CIFR | 4 | — | +5.66 | — | SOFT_A | 0.84 | yes | — |
| CBRS | 4 | -5.41 | -5.10 | `held` | SOFT_A | 0.72 | no | not_looked_up |
| RGTI | 4 | -5.01 | -5.10 | `held` | SOFT_A | 0.88 | no | not_looked_up |
| IONQ | 4 | — | -4.67 | — | B | 0.79 | yes | — |
| AXTI | 4 | -5.48 | -3.72 | `held` | B | 0.91 | no | not_looked_up |
| COIN | 4 | -4.21 | -3.56 | `held` | B | 0.78 | no | not_looked_up |
| SMCI | 4 | -6.29 | -3.43 | `held` | B | 0.68 | no | not_looked_up |
| RIVN | 4 | — | -3.35 | — | B | 0.79 | yes | — |
| DELL | 4 | -4.01 | -3.27 | `held` | B | 0.56 | no | not_looked_up |
| INTC | 4 | -2.87 | +2.40 | `reversed` | master | — | yes | not_looked_up |
| MU | 4 | — | -1.83 | — | C | 0.60 | yes | — |
| CRWV | 4 | — | +1.30 | — | C | 0.61 | yes | — |
| NVDA | 4 | -2.38 | +0.07 | `faded` | master,focus | — | yes | not_looked_up |
| IREN | 4 | -5.60 | — | `no_close` | C | 0.87 | yes | not_looked_up |
| LAES | 4 | -6.36 | — | `no_close` | B | 0.42 | yes | not_looked_up |
| AOMC | 3 | — | +24.15 | — | TECH_WATCH | 1.98 | no | — |
| FUBO | 3 | — | +10.43 | — | SOFT_A | 1.27 | no | — |
| ALOY | 3 | — | +9.31 | — | TECH_WATCH | 1.62 | no | — |
| DJT | 3 | — | -9.18 | — | TECH_WATCH | 1.70 | yes | — |
| QNT | 3 | — | -7.28 | — | SOFT_A | 0.82 | no | — |
| WHR | 3 | — | +6.90 | — | B | 0.64 | no | — |
| ACDC | 3 | — | +6.80 | — | TECH_WATCH | 1.09 | no | — |
| DAVE | 3 | — | -6.60 | — | TECH_WATCH | 1.17 | no | — |
| YOU | 3 | — | +6.54 | — | SOFT_A | 0.92 | no | — |
| FIP | 3 | — | +6.36 | — | TECH_WATCH | 1.79 | no | — |
| PLAY | 3 | — | +6.25 | — | B | 0.95 | no | — |
| TSHA | 3 | — | +5.81 | — | TECH_WATCH | 1.11 | no | — |
| BOOT | 3 | — | +5.60 | — | SOFT_A | 1.66 | no | — |
| LUNR | 3 | — | -5.56 | — | B | 0.81 | no | — |

*86 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-28/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

