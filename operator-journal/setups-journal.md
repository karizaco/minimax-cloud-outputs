# A private setups journal, cross-checked against the fleet's screens

> **Provenance.** Source: a private trading journal (2,967 rows, entries 2010–2026), enriched upstream with daily price history. Built: 2026-12-01 by `scripts/build_journal_view.py`. Screen verdicts measured on shibui session **2026-11-27**. The private input is not published; the five columns that carry the journal owner's own prose — `comment` (76 rows), `notes_raw` (6), `outcome_note`, `catalyst_text` and `theme` — were emptied before publication, affecting 82 rows in total. The raw setup label (`setup_raw`, 623 rows) and the co-trader's name (`co_traders`, 28 rows) are **published**. The owner cleared them on 2026-12-01, and the earlier redaction guarded nothing — those cells were already fetchable from this repository's history by SHA.
>
> **What is published.** `setups-journal.csv` carries **59 columns in a fixed contract**, not a copy of the enriched file: the journal owner's own columns (42), the branch verdict on each entry (7) and the provenance of how the row was resolved (10). The 74 columns of the enriched build that no published verdict reads are internal and are named, with a count, in `_manifest.json` under `columns_dropped`. The spreadsheet is the upstream source of truth; the enriched parameter set is machinery that exists to produce the verdict.
>
> **The audit trail is one flag away.** Every feature a published verdict READS — the 48 columns the branch predicates and the reversal gates actually use — is in the contract's `input` group and is published with `--with-verdict-inputs`. It is off by default. One of those inputs was itself missing and has been added: `close_20d_ago`, the F8_trend gate's number, was computed by the matcher but never written, so the verdict used to ship without it.
>
> **Which branch definitions the verdicts use.** **All eleven are on `main`.** Seven shipped as they stood, plus four that changed on **2026-11-30**: the Anticipation coil re-specified as an eight-leg contraction, `U_stockbee_dep` (the delayed entry point), `D_qullamaggie_ep_smallmid` (the small/mid-cap tier of the gap-up screen) and `V_peoplewish_shoryuken` (the shoryuken screen).
>
> **The eleventh — `V_peoplewish_shoryuken` (the shoryuken screen) — landed on `main` on 2026-12-01.** Until it did, **14 rows in this file (1 international, 13 US) matched it and nothing else** — AIRS, ALTO, DFDV, DVLT, FAB, GEOS, KULR, MBX, ONCY, QBTS, SHLS, VNCE — and the coverage figures below would have read 373 (37.1%) international and 1,094 (69.3%) US. The definitions these verdicts were measured against are byte-identical to the ones now shipping. The shoryuken screen's definition and the O'Neill high-tight-flag definition are both recorded in the migration repo's improvement record of 2026-11-30; the finding, the landing, and the numbers above are the same record.

## Summary

One private journal of historical setups, joined to daily price history and to the sweep's branch definitions.

Every row then answers one question: would a published screen have covered this? 2,584 of the 2,967 do.

Three things a reader should know before the tables.

**It is a scan log, not a trade blotter.** Only 21.0% of rows carry a setup label and 13.4% carry a rating; the `row_type` column splits the file into 2,138 `watchlist_scan` rows, 499 labelled `trade` rows, 190 unlabelled trades, 124 annual ranked-list snapshots and 16 undated rows. Every percentage below is over the whole file unless it says otherwise, so the file's own mix is part of what each number means.

**The screens cover 37% of the international entries against 70% of the US entries.**

373 of 1,006 enriched international rows (37.2%) match at least one shipped branch, against 1,107 of 1,578 US rows (70.2%).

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

**Read the international column as the branch *shape* applied to an off-US entry, not as a production claim.** Every branch's own SQL runs on a US universe (`exchange IN (NYSE, NASDAQ, AMEX)`), so no branch fires off-US today. The column answers "what would this screen have covered if it ran there", which is the only question the journal can answer about those venues.

| branch | status | international | % | US | % |
|---|---|---|---|---|---|
| `A_stockbee_4pct` | shipped | 343 | 34.1% | 967 | 61.3% |
| `B_stockbee_ep9m` | shipped | 53 | 5.3% | 418 | 26.5% |
| `C_qullamaggie_rs` | shipped | 27 | 2.7% | 310 | 19.6% |
| `E_qullamaggie_5d_gainers` | shipped | 7 | 0.7% | 99 | 6.3% |
| `D_qullamaggie_ep` | shipped | 3 | 0.3% | 95 | 6.0% |
| `U_stockbee_dep` | shipped 2026-11-30 | 104 | 10.3% | 376 | 23.8% |
| `D_qullamaggie_ep_smallmid` | shipped 2026-11-30 | 13 | 1.3% | 100 | 6.3% |
| `K_stockbee_anticipation` | re-specified 2026-11-30 | 1 | 0.1% | 2 | 0.1% |
| `G_peoplewish` | shipped | 16 | 1.6% | 326 | 20.7% |
| `V_peoplewish_shoryuken` | shipped 2026-12-01 | 3 | 0.3% | 25 | 1.6% |
| **any branch** | | **374** | **37.2%** | **1,107** | **70.2%** |

`F_qullamaggie_5d_losers` is not in the table because it matches nothing in this journal — a 5-day loser is the opposite of what this book holds. The international denominators carry no market-cap gate, because shibui holds no market cap for the off-US venues; the US figures are gated at $300M, and without that gate the US rate is **86.2%** (254 US rows fall below the floor).

The branch names are the fleet's own published vocabulary, and the matching is computed from the same daily bars the branch SQL reads. It is not a simulation of a past fire: a screen that fired on 2026-11-27 would have published a different set from the same data.

Two rows of that table are corrections to the previous version of this brief. `G_peoplewish` was excluded on the belief that it reads shibui's ownership and IPO tables; it is an ADR% + dollar-volume screen (`filters.md` §G) and a price history does express it, so it is now in the table — it matches 16 international and 326 US rows, 20 of them US rows that no other branch matches. `V_peoplewish_shoryuken` matches 25 US rows, 13 of them that no other branch matches. Together they move the US rate from 68.1% to 70.2%. `G_peoplewish` is on `main`; `V_peoplewish_shoryuken` reached `main` on 2026-12-01, and while it was unlanded the US rate would have read 69.3%.

Every row above measures a branch that ships today. Four of them changed on 2026-11-30 — the coil was re-specified and three branches were added — and the coverage numbers barely moved: only 13 international rows and 25 US rows are matched by one of the four and nothing else, so the gap between the international and US rates is a property of the suite itself, not of those changes.

### Why the international gap is not only the dollar floor

| floor on the suite's dollar-volume leg | international hit rate | branch hits gained |
|---|---|---|
| as shipped | 37.2% (374) | — |
| $10M everywhere | 38.7% (389) | +15 |
| $2M everywhere | 43.6% (439) | +65 |
| $1M everywhere | 46.4% (467) | +93 |

Every row of that ladder comes from the same matcher that produces the published verdicts, with the dollar-volume leg moved and nothing else changed. (The previous version of this table mixed two matchers across its rows — its "as shipped" row came from the shipped matcher and its lowered rows from an older one — so the rows were not comparable with each other.)

Only 5.8% of international entries clear the suite's $50M dollar floor where 44.4% of US entries do, and the median international entry carries fifty times less dollar liquidity. Moving every dollar-volume leg down to $1M recovers nine points and still lands forty short of the US rate without its market-cap gate. The rest is that the two populations are not the same shape on the day:

| metric | international | US |
|---|---|---|
| day change % | 9.86 | 10.19 |
| volume / ADV30 | **3.53** | 1.93 |
| ADR% (20d) | 4.14 | 5.77 |
| RS 3m % | 18.13 | 26.14 |
| gap % | 1.29 | 2.11 |
| distance from SMA50 % | 15.23 | 18.89 |
| median 20-day average dollar volume | **$718,373** | **$35,690,769** |

A US entry in this journal is an extended, volatile, liquid stock breaking out: it was up 26% over three months, sitting 19% above its 50-day average, in a tape averaging a 5.8% daily range. The international entry moved the same amount on the day but on nearly twice the relative volume, from a much less extended prior move, in a quieter tape. The median international entry carries fifty times less dollar liquidity. **No threshold change inside the existing branches expresses that difference**, which is why the recommendation in the fleet-facing finding is a separate screen rather than a re-tiered floor.

### Where the enrichment succeeded and where it did not

| venue | rows | enriched | rate | matched any branch |
|---|---|---|---|---|
| TSE | 287 | 259 | 90.2% | 51.9% |
| LSE | 139 | 130 | 93.5% | 18.7% |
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

**`setups-journal.csv`** — one row per journal entry, **59 columns in a fixed contract**. It carries the 42 columns the owner fills, the 7 that carry the branch verdict, and the 10 that record where the row came from. Five of the owner's own — `comment`, `notes_raw`, `outcome_note`, `catalyst_text` and `theme` — are emptied before publication. The 74 columns of the enriched build that no published verdict reads are internal, and are named with a count in `_manifest.json` under `columns_dropped`.

**`setup-archetypes.csv`** — the 15 setup archetypes the 623 labels collapse into, with the rows behind each and the number of distinct label spellings each one collapsed. The table carries no spelling list of its own. The raw labels themselves are published row by row in `setup_raw`, and this table's aggregates are the counts. Label fragmentation is the reason a classification is needed at all: the same setup appears under several spellings, so the archetype is inferred from the label text rather than read off it.

**`schema.csv`** — the column contract: every column, where it came from, and what it means. It is the schema the artifact would have to keep if the journal were rebuilt.

**`_manifest.json`** — the provenance record: the input's SHA-256, the row and column counts, a per-column coverage table, and the redaction counts.

**The redaction.** Five columns carry the journal owner's own prose and are emptied before publication: `comment` (76 rows — free-text notes, sizing notes, references to private communities), `notes_raw` (6 rows — the journal's own scratch column, the one with no header), `outcome_note`, `catalyst_text` and `theme`. Each column is kept rather than dropped, so the schema does not move, and each count is published here and in the manifest, so the removal is visible rather than inferred. **Two columns that used to be emptied are now published**: `setup_raw`, the raw setup label (623 rows), and `co_traders`, a third party's name (28 rows). The owner cleared them on 2026-12-01, and the redaction was not protecting anything. Those cells were already fetchable from this repository's history by SHA, and the archetype vocabulary published here names the same families. Every derived column is published as it stands, and so is every aggregate — the coverage numbers, the archetype counts and the label counts are unchanged by the redaction.

## Caveats and method

**Every number here describes a winners-only sample.** The journal records entries that worked in retrospect. A screen matching 70% of them is not evidence of edge. The contamination figures in the fleet-facing finding mean "matched this other archetype", not "matched a loser".

Joining `derived/setup-journal.csv` would turn description into measurement. It has not been done.

**International symbol resolution is strict, and it matters.** A symbol is accepted only when the price provider's own exchange string matches the journal's venue. A looser first pass accepted 26 tickers that resolved to entirely different instruments — one well-known ticker resolved to a large-cap US automaker on a US exchange — because a bare ticker string resolves to a US listing when the local one is absent. Every published international row carries `venue_verified`.

**Currency is handled by the type of each leg.** Ratios are currency-invariant and are evaluated in local currency; the price floor and the dollar-volume floors are USD constructs and are converted at the rate on the entry date. Getting this wrong is not subtle: an earlier pass applied a USD price floor to a local price, which admits or rejects a row on a unit mismatch rather than on its shape.

**The screen verdicts are recomputable from the published file.** The 31 window fields the branch definitions read are written out, together with the entry-level fields they read (close, open, high, low, volume, previous close and previous volume, the 30-session mean volume, the 20-day ADR% and dollar volume, the 50-session mean, and the close's position in the day's range), so the matcher can be re-run against the CSV alone: all 2,584 enriched rows reproduce their own stored verdict, with no mismatches.

**Screen definitions: all eleven ship.** The coverage table above measures the branches as they stand after 2026-11-30, when the Anticipation coil was re-specified as an eight-leg contraction and three branches were added: `U_stockbee_dep` (the delayed entry point), `D_qullamaggie_ep_smallmid` (the small/mid-cap tier of the gap-up screen) and `V_peoplewish_shoryuken` (the shoryuken screen). All eleven are on `main` as of 2026-12-01, so every row in this file measures a screen that ships today. The finding, the landing and the measurement are all recorded in the migration repo's improvement record of 2026-11-30.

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
| known degradation | Madrid 7.0% enriched; the suite's own SQL is US-only, so every international figure is the branch shape applied off-US |
