# The operator's setups journal, cross-checked against the fleet's screens

> **Provenance.** Source: the operator's private trading journal (2,967 rows, entries 2010-05-11 → 2026-10-26), enriched upstream with daily price history. Built: 2026-11-30 by `scripts/build_journal_view.py`. Screen verdicts measured on shibui session **2026-11-27**. The private input is not published; the `comment` column was emptied before publication (76 rows).
>
> **Which branch definitions the verdicts use.** The eight branches on `main`, with three changes: the Anticipation coil re-specified, and two branches added that are **proposed and not yet on `main`** — `L_stockbee_dep` and `D_qullamaggie_ep_smallmid`. So seven of the ten evaluated branches are shipped as they stand, and three are the proposed definitions from the finding recorded in the migration repo on 2026-11-30. The seven shipped branches' verdicts are the ones to read as measuring today's suite; the other three will move again when the finding lands.

## Summary

The operator's own historical setups, joined to daily price history and to the sweep's branch definitions.

Every row then answers one question: would a published screen have covered this? 2,584 of the 2,967 do.

Three things a reader should know before the tables.

**It is a scan log, not a trade blotter.** Only 21.0% of rows carry a setup label and 13.4% carry a rating; the `row_type` column splits the file into 2,138 `watchlist_scan` rows, 499 labelled `trade` rows, 190 unlabelled trades, 124 annual ranked-list snapshots and 16 undated rows. Every percentage below is over the whole file unless it says otherwise, so the file's own mix is part of what each number means.

**The screens cover the international half at less than half the US rate.**

373 of 1,006 enriched international rows (37.1%) match at least one shipped branch, against 1,074 of 1,578 US rows (68.1%).

The cause is measured, not assumed, and only partly the dollar-volume floor — see the coverage section.

**The journal is winners only.** There is no control group inside it, so every "hit rate" here is a description, not evidence of edge.

The fleet's own `derived/setup-journal.csv` — 450 rows, including the fades and reversals — is the control that would settle it. It is **not joined** here.

## Data tables

### What the journal contains

| row_type | rows | share | has a date | has a setup label | has a rating |
|---|---|---|---|---|---|
| `watchlist_scan` | 2,138 | 72.1% | 100% | 0% | 0% |
| `trade` | 499 | 16.8% | 100% | 100% | 68% |
| `trade_unlabelled` | 190 | 6.4% | 100% | 0% | 100% |
| `annual_list` | 124 | 4.2% | 19% | 100% | 12% |
| `undated` | 16 | 0.5% | 0% | 100% | 0% |

The table is a scanner output with a thin trade log on top, and the split is not cosmetic. The 124 `annual_list` rows are ranked year-end lists, not trades: they have a setup-shaped label 100% of the time but an entry date only 19% of the time, and no entry rule at all. Mixing them into a coverage number inflates it with rows that could never have been caught by an entry screen, because they have no entry.

### Which published screens would have covered each entry

Enriched rows only: 1,578 US and 1,006 international.

| branch | status | international | % | US | % |
|---|---|---|---|---|---|
| `A_stockbee_4pct` | shipped | 343 | 34.1% | 967 | 61.3% |
| `B_stockbee_ep9m` | shipped | 53 | 5.3% | 418 | 26.5% |
| `C_qullamaggie_rs` | shipped | 27 | 2.7% | 310 | 19.6% |
| `E_qullamaggie_5d_gainers` | shipped | 7 | 0.7% | 99 | 6.3% |
| `D_qullamaggie_ep` | shipped | 3 | 0.3% | 95 | 6.0% |
| `L_stockbee_dep` | **proposed** | 104 | 10.3% | 376 | 23.8% |
| `D_qullamaggie_ep_smallmid` | **proposed** | 13 | 1.3% | 100 | 6.3% |
| `K_stockbee_anticipation` | **re-specified** | 1 | 0.1% | 2 | 0.1% |
| **any shipped branch** | | **362** | **36.0%** | **1,063** | **67.4%** |
| any branch, proposed included | | 373 | 37.1% | 1,074 | 68.1% |

`G_peoplewish` is not in this table and is not a miss: it reads shibui's ownership and IPO tables, and a price history cannot express it. The international denominators carry no market-cap gate, because shibui holds no market cap for the off-US venues; the US figures are gated at $300M, and without that gate the US rate is 81.1%.

The branch names are the fleet's own published vocabulary, and the matching is computed from the same daily bars the branch SQL reads. It is not a simulation of a past fire: a screen that fired on 2026-11-27 would have published a different set from the same data.

Three of the ten rows above are the **proposed** definitions, not the ones on `main`: `K_stockbee_anticipation` is the re-specified coil, and `L_stockbee_dep` and `D_qullamaggie_ep_smallmid` do not exist on `main` yet. Their rows will move when that finding lands; the other seven measure today's suite as it stands. The headline barely moves with them — only 11 rows on each side are matched by a proposed branch and nothing else — so the coverage gap is a property of the shipped suite rather than of the proposal.

### Why the international gap is not only the dollar floor

| floor on 20-day average dollar volume | international hit rate | branch hits gained |
|---|---|---|
| $50M (as shipped) | 37.1% | — |
| $10M | 39.5% | +73 |
| $2M | 45.8% | +194 |
| $1M | 49.3% | +257 |

Dropping the dollar floor to $1M recovers twelve points and still lands thirty below the US rate. The rest is that the two populations are not the same shape on the day:

| metric | international | US |
|---|---|---|
| day change % | 9.86 | 10.19 |
| volume / ADV30 | **3.53** | 1.93 |
| ADR% (20d) | 4.14 | 5.77 |
| RS 3m % | 18.13 | 26.14 |
| gap % | 1.29 | 2.14 |
| distance from SMA50 % | 15.23 | 18.90 |
| median 20-day average dollar volume | **$718,373** | **$35,690,769** |

A US entry in this journal is an extended, volatile, liquid stock breaking out: it was up 26% over three months, sitting 19% above its 50-day average, in a tape averaging a 5.8% daily range. The international entry moved the same amount on the day but on nearly twice the relative volume, from a much less extended prior move, in a quieter tape. The median international entry carries fifty times less dollar liquidity. **No threshold change inside the existing branches expresses that difference**, which is why the recommendation in the fleet-facing finding is a separate screen rather than a re-tiered floor.

### Where the enrichment succeeded and where it did not

| venue | rows | enriched | rate | matched any branch |
|---|---|---|---|---|
| TSE | 287 | 259 | 90.2% | 51.9% |
| LSE | 139 | 130 | 93.5% | 18.0% |
| GPW | 131 | 119 | 90.8% | 23.7% |
| TWSE | 123 | 98 | 79.7% | 32.5% |
| ASX | 102 | 92 | 90.2% | 14.7% |
| OMX SE | 85 | 77 | 90.6% | 23.5% |
| Euronext | 62 | 59 | 95.2% | 41.9% |
| XETRA | 56 | 48 | 85.7% | 48.2% |
| BVME | 43 | 3 | **7.0%** | 4.7% |
| OMX NO | 37 | 32 | 86.5% | 18.9% |
| SGX | 32 | 31 | 96.9% | 9.4% |
| SIX | 21 | 18 | 85.7% | 57.1% |

Madrid is the outlier and it is a data-availability problem, not a market problem: 40 of 43 Madrid tickers could not be resolved against a price history that carries them. Every other major venue lands between 80% and 100%.

## Per-item detail

**`setups-journal.csv`** — one row per journal entry, 117 columns. The 91 derived columns carry the price, volume, volatility, relative-strength and screen-verdict features computed at the entry date; the 3 identity columns are `ticker`, `exchange` and `row_type`; the 5 columns that hold the operator's own words are `setup_raw`, `rating`, `comment`, `co_traders` and `joplin`; and 17 columns are present and empty because only the operator can fill them — entry time and price, the stop, the catalyst, the theme, the exit, the outcome, the hold length, the move, the reward-to-risk ratio. Nothing was fabricated into them.

**`setup-archetypes.csv`** — the 15 setup archetypes the 623 labels collapse into, with the rows behind each, the number of distinct label spellings, and the spellings themselves. Label fragmentation is the reason a classification is needed at all: the same setup appears under several spellings, so the archetype is inferred from the label text rather than read off it.

**`schema.csv`** — the column contract: every column, where it came from, and what it means. It is the schema the artifact would have to keep if the journal were rebuilt.

**`_manifest.json`** — the provenance record: the input's SHA-256, the row and column counts, a per-column coverage table, and the redaction count.

**The redaction.** The `comment` column holds the operator's free-text notes: their own words about a setup, their sizing notes, and references to private communities. It is emptied before publication, on 76 rows. The column is kept rather than dropped so the schema does not move. The count is published here and in the manifest, so the removal is visible rather than inferred. `co_traders` is derived from those same comments and is **not** redacted: it names which public setup family an entry came from, which is the same information already carried by `archetype_source`.

## Caveats and method

**Every number here describes a winners-only sample.** The journal records entries that worked in retrospect. A screen matching 68% of them is not evidence of edge. The contamination figures in the fleet-facing finding mean "matched this other archetype", not "matched a loser".

Joining `derived/setup-journal.csv` would turn description into measurement. It has not been done.

**International symbol resolution is strict, and it matters.** A symbol is accepted only when the price provider's own exchange string matches the journal's venue. A looser first pass accepted 26 tickers that resolved to entirely different instruments — one well-known ticker resolved to a large-cap US automaker on a US exchange — because a bare ticker string resolves to a US listing when the local one is absent. Every published international row carries `venue_verified`.

**Currency is handled by the type of each leg.** Ratios are currency-invariant and are evaluated in local currency; the price floor and the dollar-volume floors are USD constructs and are converted at the rate on the entry date. Getting this wrong is not subtle: an earlier pass applied a USD price floor to a local price, which admits or rejects a row on a unit mismatch rather than on its shape.

**The screen verdicts are recomputable from the published file.** The 17 window fields the branch definitions read are written out, so the matcher can be re-run against the CSV alone: all 2,584 enriched rows reproduce their own stored verdict, with no mismatches.

**Screen definitions: seven shipped, three proposed.** The coverage table above uses the eight branches on `main` with the Anticipation coil re-specified, plus two proposed branches that are not on `main` yet. The seven shipped branches' rows measure today's suite; the coil row and the two proposed-branch rows will move when the finding lands. That finding is recorded in the migration repo's improvement record of 2026-11-30.

## Source health

| what | state |
|---|---|
| journal rows | 2,967 read, 2,967 published |
| enriched | 2,584 (87.1%) |
| not enriched | 135 no price history at the entry date · 133 symbol not resolvable · 115 no entry date |
| price history | daily bars from one provider, 10-year window, 994 of 1,006 international entries matched the entry date exactly and 12 within one day |
| FX | 13 currency pairs, daily history, the rate on the entry date ± 8 days |
| symbols | 682 of 776 distinct (ticker, venue) pairs resolved, 100% venue-verified |
| screen verdicts | 2,584 of 2,584 rows reproduce their own stored verdict |
| known degradation | Madrid 7.0% enriched; `G_peoplewish` not evaluable from a price history |
