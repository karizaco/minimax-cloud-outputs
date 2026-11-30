**The operator's setups journal, cross-checked against the fleet's screens**

- **Provenance.** Source: the operator's private trading journal (2,967 rows, entries 2010-05-11 → 2026-10-26), enriched upstream with daily price history and the suite's branch definitions. Built: 2026-11-30 by `scripts/build_journal_view.py`.
- Screen verdicts measured on shibui session **2026-11-27**. The private input is not published; the `comment` column was emptied before publication (76 rows).

**Summary**

- This is the operator's own historical record of setups, joined to daily price history and to the branch definitions the daily sweep ships with, so that the question "would a published screen have covered this?" has an answer for 2,584 of the journal's 2,967 rows.

Three things a reader should know before the tables.

- **It is a scan log, not a trade blotter.** Only 21.0% of rows carry a setup label and 13.4% carry a rating;
- the `row_type` column splits the file into 2,138 `watchlist_scan` rows, 499 labelled `trade` rows, 190 unlabelled trades, 124 annual ranked-list snapshots and 16 undated rows.
- Every percentage below is over the whole file unless it says otherwise, so the file's own mix is part of what each number means.

- **The screens cover the international half at less than half the US rate.** 373 of 1,006 enriched international rows (37.1%) match at least one shipped branch, against 1,074 of 1,578 US rows (68.1%).
- The cause is measured, not assumed, and it is only partly the dollar-volume floor — see the coverage section.

- **The journal is winners only.** There is no control group inside it, so every "hit rate" here is a description of what the screens matched, not evidence that the screens have edge.
- The fleet's own `derived/setup-journal.csv` — 450 rows, including the fades and reversals — is the control that would settle it, and it is **not joined** in this artifact.

**Data tables**

**What the journal contains**

- **row_type**: `watchlist_scan` · **rows**: 2,138 · **share**: 72.1% · **has a date**: 100% (+2 more column(s) in the artifact table)
- **row_type**: `trade` · **rows**: 499 · **share**: 16.8% · **has a date**: 100% (+2 more column(s) in the artifact table)
- **row_type**: `trade_unlabelled` · **rows**: 190 · **share**: 6.4% · **has a date**: 100% (+2 more column(s) in the artifact table)
- **row_type**: `annual_list` · **rows**: 124 · **share**: 4.2% · **has a date**: 19% (+2 more column(s) in the artifact table)
- **row_type**: `undated` · **rows**: 16 · **share**: 0.5% · **has a date**: 0% (+2 more column(s) in the artifact table)

- The table is a scanner output with a thin trade log on top, and the split is not cosmetic. The 124 `annual_list` rows are ranked year-end lists, not trades:
- they have a setup-shaped label 100% of the time but an entry date only 19% of the time, and no entry rule at all.
- Mixing them into a coverage number inflates it with rows that could never have been caught by an entry screen, because they have no entry.

**Which published screens would have covered each entry**

Enriched rows only: 1,578 US and 1,006 international.

- **branch**: `A_stockbee_4pct` · **international**: 343 · **%**: 34.1% · **US**: 967 (+1 more column(s) in the artifact table)
- **branch**: `L_stockbee_dep` · **international**: 104 · **%**: 10.3% · **US**: 376 (+1 more column(s) in the artifact table)
- **branch**: `B_stockbee_ep9m` · **international**: 53 · **%**: 5.3% · **US**: 418 (+1 more column(s) in the artifact table)
- **branch**: `C_qullamaggie_rs` · **international**: 27 · **%**: 2.7% · **US**: 310 (+1 more column(s) in the artifact table)
- **branch**: `D_qullamaggie_ep_smallmid` · **international**: 13 · **%**: 1.3% · **US**: 100 (+1 more column(s) in the artifact table)
- **branch**: `E_qullamaggie_5d_gainers` · **international**: 7 · **%**: 0.7% · **US**: 99 (+1 more column(s) in the artifact table)
- **branch**: `D_qullamaggie_ep` · **international**: 3 · **%**: 0.3% · **US**: 95 (+1 more column(s) in the artifact table)
- **branch**: `K_stockbee_anticipation` · **international**: 1 · **%**: 0.1% · **US**: 2 (+1 more column(s) in the artifact table)
- **branch**: any branch · **international**: 373 · **%**: 37.1% · **US**: 1,074 (+1 more column(s) in the artifact table)

- `G_peoplewish` is not in this table and is not a miss: it reads shibui's ownership and IPO tables, and a price history cannot express it.
- The international denominators carry no market-cap gate, because shibui holds no market cap for the off-US venues;
- the US figures are gated at $300M, and without that gate the US rate is 81.1%.

- The branch names are the fleet's own published vocabulary, and the matching is computed from the same daily bars the branch SQL reads.
- It is not a simulation of a past fire: a screen that fired on 2026-11-27 would have published a different set from the same data.

**Why the international gap is not only the dollar floor**

- **floor on 20-day average dollar volume**: $50M (as shipped) · **international hit rate**: 37.1% · **branch hits gained**: —
- **floor on 20-day average dollar volume**: $10M · **international hit rate**: 39.5% · **branch hits gained**: +73
- **floor on 20-day average dollar volume**: $2M · **international hit rate**: 45.8% · **branch hits gained**: +194
- **floor on 20-day average dollar volume**: $1M · **international hit rate**: 49.3% · **branch hits gained**: +257

- Dropping the dollar floor to $1M recovers twelve points and still lands thirty below the US rate.
- The rest is that the two populations are not the same shape on the day:

- **metric**: day change % · **international**: 9.86 · **US**: 10.19
- **metric**: volume / ADV30 · **international**: 3.53 · **US**: 1.93
- **metric**: ADR% (20d) · **international**: 4.14 · **US**: 5.77
- **metric**: RS 3m % · **international**: 18.13 · **US**: 26.14
- **metric**: gap % · **international**: 1.29 · **US**: 2.14
- **metric**: distance from SMA50 % · **international**: 15.23 · **US**: 18.90
- **metric**: median 20-day average dollar volume · **international**: $718,373 · **US**: $35,690,769

- A US entry in this journal is an extended, volatile, liquid stock breaking out:
- it was up 26% over three months, sitting 19% above its 50-day average, in a tape averaging a 5.8% daily range.
- The international entry moved the same amount on the day but on nearly twice the relative volume, from a much less extended prior move, in a quieter tape.
- The median international entry carries fifty times less dollar liquidity.
- **No threshold change inside the existing branches expresses that difference**, which is why the recommendation in the fleet-facing finding is a separate screen rather than a re-tiered floor.

**Where the enrichment succeeded and where it did not**

- **venue**: TSE · **rows**: 287 · **enriched**: 259 · **rate**: 90.2% (+1 more column(s) in the artifact table)
- **venue**: LSE · **rows**: 139 · **enriched**: 130 · **rate**: 93.5% (+1 more column(s) in the artifact table)
- **venue**: GPW · **rows**: 131 · **enriched**: 119 · **rate**: 90.8% (+1 more column(s) in the artifact table)
- **venue**: TWSE · **rows**: 123 · **enriched**: 98 · **rate**: 79.7% (+1 more column(s) in the artifact table)
- **venue**: ASX · **rows**: 102 · **enriched**: 92 · **rate**: 90.2% (+1 more column(s) in the artifact table)
- **venue**: OMX SE · **rows**: 85 · **enriched**: 77 · **rate**: 90.6% (+1 more column(s) in the artifact table)
- **venue**: Euronext · **rows**: 62 · **enriched**: 59 · **rate**: 95.2% (+1 more column(s) in the artifact table)
- **venue**: XETRA · **rows**: 56 · **enriched**: 48 · **rate**: 85.7% (+1 more column(s) in the artifact table)
- **venue**: BVME · **rows**: 43 · **enriched**: 3 · **rate**: 7.0% (+1 more column(s) in the artifact table)
- **venue**: OMX NO · **rows**: 37 · **enriched**: 32 · **rate**: 86.5% (+1 more column(s) in the artifact table)
- **venue**: SGX · **rows**: 32 · **enriched**: 31 · **rate**: 96.9% (+1 more column(s) in the artifact table)
- **venue**: SIX · **rows**: 21 · **enriched**: 18 · **rate**: 85.7% (+1 more column(s) in the artifact table)

- Madrid is the outlier and it is a data-availability problem, not a market problem: 40 of 43 Madrid tickers could not be resolved against a price history that carries them.
- Every other major venue lands between 80% and 100%.

**Per-item detail**

- **`setups-journal.csv`** — one row per journal entry, 117 columns. The 91 derived columns carry the price, volume, volatility, relative-strength and screen-verdict features computed at the entry date;
- the 3 identity columns are `ticker`, `exchange` and `row_type`; the 5 columns that hold the operator's own words are `setup_raw`, `rating`, `comment`, `co_traders` and `joplin`;
- and 17 columns are present and empty because only the operator can fill them —
- entry time and price, the stop, the catalyst, the theme, the exit, the outcome, the hold length, the move, the reward-to-risk ratio. Nothing was fabricated into them.

- **`setup-archetypes.csv`** — the 15 setup archetypes the 623 labels collapse into, with the rows behind each, the number of distinct label spellings, and the spellings themselves.
- Label fragmentation is the reason a classification is needed at all:
- the same setup appears under several spellings, so the archetype is inferred from the label text rather than read off it.

**`schema.csv`** — the column contract: every column, where it came from, and what it means. It is the schema the artifact would have to keep if the journal were rebuilt.

**`_manifest.json`** — the provenance record: the input's SHA-256, the row and column counts, a per-column coverage table, and the redaction count.

- **The redaction.** The `comment` column holds the operator's free-text notes: their own words about a setup, their sizing notes, and references to private communities.
- It is emptied before publication, on 76 rows. The column is kept rather than dropped so the schema does not move.
- The count is published here and in the manifest, so the removal is visible rather than inferred.
- `co_traders` is derived from those same comments and is **not** redacted: it names which public setup family an entry came from, which is the same information already carried by `archetype_source`.

**Caveats and method**

- **Every number here describes a winners-only sample.** The journal records entries that worked in retrospect.
- A screen matching 68% of them is not evidence that the screen has an edge, and the contamination figures in the fleet-facing finding mean "matched this other archetype", not "matched a loser".
- Joining `derived/setup-journal.csv` is what would turn description into measurement, and it has not been done.

- **International symbol resolution is strict, and it matters.** A symbol is accepted only when the price provider's own exchange string matches the journal's venue.
- A looser first pass accepted 26 tickers that resolved to entirely different instruments — one well-known ticker resolved to a large-cap US automaker on a US exchange —
- because a bare ticker string resolves to a US listing when the local one is absent. Every published international row carries `venue_verified`.

- **Currency is handled by the type of each leg.** Ratios are currency-invariant and are evaluated in local currency;
- the price floor and the dollar-volume floors are USD constructs and are converted at the rate on the entry date. Getting this wrong is not subtle:
- an earlier pass applied a USD price floor to a local price, which admits or rejects a row on a unit mismatch rather than on its shape.

- **The screen verdicts are recomputable from the published file.** The 17 window fields the branch definitions read are written out, so the matcher can be re-run against the CSV alone:
- all 2,584 enriched rows reproduce their own stored verdict, with no mismatches.

- **Screen definitions are the shipped ones.** The coverage table above was computed against the branch set as it ships today.
- Two branches have since been re-specified — the Anticipation coil and the delayed-reaction branch — so the numbers for those two will move when the new definitions land.
- That finding is recorded in the migration repo's improvement record.

**Source health**

- **what**: journal rows · **state**: 2,967 read, 2,967 published
- **what**: enriched · **state**: 2,584 (87.1%)
- **what**: not enriched · **state**: 135 no price history at the entry date · 133 symbol not resolvable · 115 no entry date
- **what**: price history · **state**: daily bars from one provider, 10-year window, 994 of 1,006 international entries matched the entry date exactly and 12 within one day
- **what**: FX · **state**: 13 currency pairs, daily history, the rate on the entry date ± 8 days
- **what**: symbols · **state**: 682 of 776 distinct (ticker, venue) pairs resolved, 100% venue-verified
- **what**: screen verdicts · **state**: 2,584 of 2,584 rows reproduce their own stored verdict
- **what**: known degradation · **state**: Madrid 7.0% enriched; `G_peoplewish` not evaluable from a price history
