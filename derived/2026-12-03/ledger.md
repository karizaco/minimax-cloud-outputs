# Ledger — what every routine saw on 2026-12-03

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-03/{master,focus,tier-a}.csv`, `earnings/2026-12-03-reactions.md`, `us-eod/2026-12-03.csv`, `us-stocks-in-play/2026-12-03-candidates.csv`, `options-flow/2026-12-03.md` · **Built:** 2026-12-09 · **Covers:** 1591 name(s) any routine mentioned; 1230 seen by two or more · read-only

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
| `screen` | 943 | 59% |
| `earnings` | 170 | 11% |
| `eod` | 1151 | 72% |
| `in_play` | 975 | 61% |
| `options_flow` | 40 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 170 | 1421 |
| `settled_change_pct` | 1151 | 440 |
| `catalyst` | 170 | 1421 |
| `sector` | 1306 | 285 |
| `rvol` | 975 | 616 |
| `gap_verdict` | 975 | 616 |
| `options_own_history_ratio` | 31 | 1560 |
| `gap_outcome` | 170 | 1421 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1421 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 152 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 18 | the scanner published a catalyst with a source |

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
| AI | 5 | -19.78 | -34.46 | `extended` | A | 7.15 | yes | sourced |
| RGTI | 5 | +8.30 | +16.12 | `extended` | TECH_WATCH | 3.19 | yes | not_looked_up |
| MSTR | 5 | -18.66 | -15.49 | `held` | TECH_WATCH | 3.40 | yes | not_looked_up |
| QBTS | 5 | +11.19 | +13.43 | `extended` | A | 2.98 | yes | not_looked_up |
| QUBT | 5 | +5.23 | +11.89 | `extended` | TECH_WATCH | 3.85 | yes | not_looked_up |
| MARA | 5 | -10.64 | -8.92 | `held` | TECH_WATCH | 1.30 | yes | not_looked_up |
| ANT | 5 | +2.50 | +8.23 | `extended` | SOFT_A | 0.52 | yes | not_looked_up |
| BMNR | 5 | -12.32 | -6.13 | `faded` | TECH_WATCH | 1.39 | yes | not_looked_up |
| MRVL | 5 | -2.26 | +4.94 | `reversed` | TECH_WATCH | 1.03 | yes | sourced |
| INTC | 5 | -2.25 | +4.23 | `reversed` | B | 0.79 | yes | not_looked_up |
| CLSK | 5 | -10.33 | -3.44 | `faded` | TECH_WATCH | 1.22 | yes | not_looked_up |
| HOOD | 5 | -10.49 | -2.94 | `faded` | TECH_WATCH | 1.58 | yes | not_looked_up |
| NVDA | 5 | -4.32 | -0.73 | `faded` | B | 0.68 | yes | not_looked_up |
| NTSK | 4 | +15.25 | +30.76 | `extended` | A | 3.13 | no | sourced |
| VSXY | 4 | -20.83 | -28.26 | `extended` | A | 7.47 | no | sourced |
| QNT | 4 | +13.00 | +27.64 | `extended` | A | 4.23 | no | not_looked_up |
| IONQ | 4 | +8.57 | +20.36 | `extended` | A | 3.32 | no | not_looked_up |
| ASST | 4 | -19.13 | -19.88 | `extended` | TECH_WATCH | 3.53 | no | not_looked_up |
| FFIV | 4 | +6.72 | +18.15 | `extended` | TECH_WATCH | 3.79 | no | not_looked_up |
| LSCC | 4 | +9.91 | +18.13 | `extended` | A | 4.36 | no | not_looked_up |
| SAIL | 4 | +6.26 | +17.65 | `extended` | TECH_WATCH | 1.86 | no | not_looked_up |
| RBRK | 4 | +5.22 | +16.37 | `extended` | TECH_WATCH | 1.10 | no | sourced |
| CYPH | 4 | — | +15.82 | — | TECH_WATCH | 2.92 | yes | — |
| WYFI | 4 | -6.67 | +14.77 | `reversed` | TECH_WATCH | 1.25 | no | not_looked_up |
| ZS | 4 | +8.44 | +14.31 | `extended` | TECH_WATCH | 1.25 | no | not_looked_up |
| PANW | 4 | +10.85 | +14.16 | `extended` | TECH_WATCH | 1.71 | no | not_looked_up |
| LYCA | 4 | -4.79 | +13.62 | `reversed` | TECH_WATCH | 1.53 | no | sourced |
| CRWD | 4 | +8.82 | +13.50 | `extended` | TECH_WATCH | 1.32 | no | not_looked_up |
| ADTN | 4 | +7.00 | +13.42 | `extended` | TECH_WATCH | 3.34 | no | not_looked_up |
| NET | 4 | +11.37 | +13.28 | `extended` | A | 2.63 | no | not_looked_up |
| TENB | 4 | +6.21 | +12.19 | `extended` | TECH_WATCH | 2.58 | no | not_looked_up |
| CBIO | 4 | -6.34 | -12.12 | `extended` | TECH_WATCH | 3.10 | no | not_looked_up |
| HRL | 4 | -6.43 | -11.60 | `extended` | A | 3.41 | no | sourced |
| FTNT | 4 | +7.54 | +11.37 | `extended` | TECH_WATCH | 2.03 | no | not_looked_up |
| OKTA | 4 | +7.92 | +10.41 | `extended` | TECH_WATCH | 1.27 | no | sourced |
| INFQ | 4 | +5.56 | +10.02 | `extended` | TECH_WATCH | 2.46 | no | not_looked_up |
| COIN | 4 | -15.09 | -9.92 | `held` | TECH_WATCH | 2.70 | no | not_looked_up |
| CRCL | 4 | -14.45 | -9.47 | `held` | TECH_WATCH | 2.19 | no | not_looked_up |
| IBM | 4 | +6.05 | +8.75 | `extended` | SOFT_A | 2.40 | no | not_looked_up |
| FSLY | 4 | +6.50 | +8.65 | `extended` | B | 0.92 | no | not_looked_up |

*326 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-03/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

