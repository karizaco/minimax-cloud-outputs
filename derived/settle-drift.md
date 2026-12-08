# Settle drift — how far the 08:00 ET EU/UK move travelled by the close

**Source:** derived read of `earnings/<date>-reactions-settled.md` (the 12:15 ET settlement pass) and the morning `earnings/<date>-reactions.md`; no source file is modified · **Built:** 2026-12-08 · **Covers:** 19 settle session(s), 2026-11-11 → 2026-12-08; 338 compared row(s) · read-only

> **Read this before the tables.**
>
> 1. **The comparison only covers rows that are in BOTH tables, and that set is
>    biased.** The settle pass re-selects its rows by the SETTLED move, so a morning
>    row whose reaction faded below the cut is not republished and its drift is never
>    measured: **216 of 554 morning EU/UK row(s) (39%) were not in the settled table.**
>    The measured drift therefore UNDERSTATES fading. 215 settled row(s) grew into the
>    table with no morning move and are not compared either.
> 2. **Small sample.** 19 session(s). A per-market figure with fewer than 5 rows
>    is printed but marked *too few to read* - one large mover sets its median.
> 3. **Descriptive only.** `held`, `extended`, `faded` and `reversed` describe the
>    path between two prints. Nothing here is a direction, a size or a recommendation.

## Summary — every session pooled

| Sessions | Compared rows | Median abs drift (pp) | Max (pp) | Rows > 1pp | Held / extended / faded / reversed |
|---|---|---|---|---|---|
| 19 | 338 | 1.15 | 12.46 | 185 (54.7%) | 153 / 147 / 37 / 1 |

**What this shows.** Of the 338 EU/UK rows that appear in both the 08:00 ET scan and the 12:15 ET settle pass, 185 (54.7%) ended more than 1pp away from the move the morning artifact printed. Of those, 147 extended, 37 faded and 1 reversed. The morning EU/UK move is a snapshot, and this is how far the snapshot was from the session's result.

**What it does not show.** It is not the drift of *every* morning row - see note 1 above: the rows that faded out of the settle table are missing, so fading is under-counted. **The extended-versus-faded split is the number that selection distorts most**: a table re-selected by the settled move keeps the reactions that grew and loses the ones that shrank, so a lopsided split here is what the method would produce even if reactions faded as often as they extended. Do not read it as a tendency. It also says nothing about the US rows, which the settle pass does not republish (the US session is open at 12:15 ET).

## By session

| Session | Compared | Median abs drift (pp) | Artifact's median | Max (pp) | Rows > 1pp | Held / ext / faded / rev | Pipeline |
|---|---|---|---|---|---|---|---|
| 2026-11-11 | 22 | 0.69 | 0.71 | 6.86 | 7 (32%) | 15 / 7 / 0 / 0 | 2026-11-11.2 |
| 2026-11-12 | 19 | 1.26 | 1.26 | 6.81 | 12 (63%) | 7 / 9 / 3 / 0 | 2026-11-12.2 |
| 2026-11-13 | 17 | 0.78 | 0.78 | 4.78 | 7 (41%) | 10 / 6 / 1 / 0 | 2026-11-12.2 |
| 2026-11-16 | 16 | 1.26 | 1.29 | 3.95 | 10 (62%) | 6 / 6 / 4 / 0 | 2026-11-16.2 |
| 2026-11-17 | 18 | 0.76 | 0.81 | 2.74 | 8 (44%) | 10 / 8 / 0 / 0 | 2026-11-16.2 |
| 2026-11-18 | 15 | 1.14 | 1.14 | 2.95 | 8 (53%) | 7 / 6 / 2 / 0 | 2026-11-16.2 |
| 2026-11-19 | 18 | 0.79 | 0.97 | 5.27 | 8 (44%) | 10 / 7 / 1 / 0 | 2026-11-20.1 |
| 2026-11-20 | 17 | 1.85 | 1.85 | 5.62 | 12 (71%) | 5 / 12 / 0 / 0 | 2026-11-20.1 |
| 2026-11-23 | 11 | 4.11 | 4.11 | 6.66 | 10 (91%) | 1 / 10 / 0 / 0 | 2026-11-20.1 |
| 2026-11-24 | 19 | 3.05 | 3.05 | 6.17 | 14 (74%) | 5 / 13 / 1 / 0 | 2026-11-20.1 |
| 2026-11-25 | 16 | 1.76 | 1.88 | 7.61 | 12 (75%) | 4 / 9 / 3 / 0 | 2026-11-20.1 |
| 2026-11-27 | 21 | 1.45 | 1.45 | 12.46 | 13 (62%) | 8 / 8 / 4 / 1 | 2026-11-20.1 |
| 2026-11-30 | 13 | 1.04 | 1.04 | 11.99 | 7 (54%) | 6 / 7 / 0 / 0 | 2026-11-20.1 |
| 2026-12-01 | 23 | 1.00 | 0.99 | 3.81 | 11 (48%) | 12 / 6 / 5 / 0 | 2026-12-01.1 |
| 2026-12-02 | 19 | 0.91 | 0.91 | 2.91 | 8 (42%) | 11 / 3 / 5 / 0 | 2026-12-01.1 |
| 2026-12-03 | 17 | 1.38 | 1.38 | 4.31 | 10 (59%) | 7 / 9 / 1 / 0 | 2026-12-03.1 |
| 2026-12-04 | 21 | 0.70 | 0.70 | 2.30 | 8 (38%) | 13 / 6 / 2 / 0 | 2026-12-03.1 |
| 2026-12-07 | 18 | 0.58 | 0.63 | 2.94 | 8 (44%) | 10 / 5 / 3 / 0 | 2026-12-03.1 |
| 2026-12-08 | 18 | 1.77 | 2.07 | 8.50 | 12 (67%) | 6 / 10 / 2 / 0 | 2026-12-03.1 |

**How to read it.** The *Artifact's median* is the figure the settle pass printed in its own `scan_to_settle` line. It takes the upper-middle value on an even count, while this view takes the true median, so the two can differ by a few hundredths on an even count; a larger gap would mean the two read different rows. A session-to-session swing in the median is not, on its own, a trend: each session has 15-25 compared rows.

## By market — every session pooled

| Market | Compared | Median abs drift (pp) | Max (pp) | Rows > 1pp | Held / ext / faded / rev | Readable? |
|---|---|---|---|---|---|---|
| sweden | 47 | 1.57 | 7.27 | 29 (62%) | 18 / 23 / 6 / 0 | yes |
| norway | 46 | 1.13 | 12.46 | 26 (56%) | 20 / 19 / 6 / 1 | yes |
| france | 36 | 1.21 | 5.37 | 19 (53%) | 17 / 16 / 3 / 0 | yes |
| germany | 32 | 1.76 | 8.50 | 23 (72%) | 9 / 22 / 1 / 0 | yes |
| poland | 31 | 0.73 | 4.84 | 11 (36%) | 20 / 9 / 2 / 0 | yes |
| uk | 31 | 1.27 | 5.14 | 18 (58%) | 13 / 15 / 3 / 0 | yes |
| denmark | 22 | 1.35 | 4.40 | 13 (59%) | 9 / 9 / 4 / 0 | yes |
| finland | 21 | 1.44 | 11.99 | 12 (57%) | 9 / 9 / 3 / 0 | yes |
| italy | 16 | 0.84 | 5.44 | 8 (50%) | 8 / 6 / 2 / 0 | yes |
| spain | 16 | 0.80 | 5.27 | 8 (50%) | 8 / 6 / 2 / 0 | yes |
| switzerland | 13 | 0.66 | 2.90 | 5 (38%) | 8 / 2 / 3 / 0 | yes |
| austria | 11 | 1.02 | 7.61 | 6 (54%) | 5 / 5 / 1 / 0 | yes |
| netherlands | 10 | 1.28 | 4.77 | 5 (50%) | 5 / 5 / 0 / 0 | yes |
| belgium | 4 | 0.66 | 1.62 | 2 (50%) | 2 / 1 / 1 / 0 | too few to read |
| ireland | 1 | 0.36 | 0.36 | 0 (0%) | 1 / 0 / 0 / 0 | too few to read |
| portugal | 1 | 0.50 | 0.50 | 0 (0%) | 1 / 0 / 0 / 0 | too few to read |

**How to read it.** A market's drift mixes two things this table cannot separate: how much of the session was still to run at 08:00 ET (close times differ by venue - most close at 11:30 ET in winter, a few earlier) and which names the per-market cap let into the table. A high figure on a thin row count is one name, not a market property.

## Coverage — morning table vs settled table

| Session | Morning EU/UK rows | Settled rows | Compared | New at settle | Morning rows not republished |
|---|---|---|---|---|---|
| 2026-11-11 | 29 | 30 | 22 | 8 | 7 (AKAST, COTN, HUBN, ICOS, IFCN, IFX, VWS) |
| 2026-11-12 | 30 | 30 | 19 | 11 | 11 (ANDF, BELA, CMB, ERA, LBW, NCOD, OHB, RAND, ...) |
| 2026-11-13 | 29 | 28 | 17 | 11 | 12 (ATS, CFR, EOLU_B, GOMX, III, MMK, MOL, OBCK, ...) |
| 2026-11-16 | 29 | 29 | 16 | 13 | 13 (BEWI, CFR, EXENS, GENO, GMAB, GOMX, GRE, MAIRE, ...) |
| 2026-11-17 | 30 | 29 | 18 | 11 | 12 (ALK_B, DBK, ENAV, FGP, LXS, OCDO, PLT, ROB, ...) |
| 2026-11-18 | 29 | 29 | 15 | 14 | 14 (AC, AG1, ASM, JET2, KEOC, MRB, NOD, SENSO, ...) |
| 2026-11-19 | 30 | 26 | 18 | 8 | 12 (ADP, AIXA, ART, ASM, ASML, ATS, BREE, DEZ, ...) |
| 2026-11-20 | 30 | 29 | 17 | 12 | 13 (CRI, CTEK, DIG, GOMX, HEM, HEX, HUBN, IFCN, ...) |
| 2026-11-23 | 28 | 27 | 11 | 16 | 17 (ABVX, CMBT, COFFEE_B, DRX, DVL, ENT, ERA, FCT, ...) |
| 2026-11-24 | 28 | 29 | 19 | 10 | 9 (1SXP, AAL, CLAS_B, CLN, COA, CRI, DEMANT, SCST, ...) |
| 2026-11-25 | 29 | 29 | 16 | 13 | 13 (ALO, BMW, CBRAIN, ELON, EYDAP, GRE, IDR, LINK, ...) |
| 2026-11-27 | 29 | 30 | 21 | 9 | 8 (CRI, HAG, HOC, IQMX, MRL, OHB, SOI, VER) |
| 2026-11-30 | 25 | 29 | 13 | 16 | 12 (AG1, BMA, DFDS, ELAN_B, ENRGY, GRG, MOH, NWL, ...) |
| 2026-12-01 | 29 | 30 | 23 | 7 | 6 (ASRNL, FNOVA_B, HUNT, LAND, ROB, SZG) |
| 2026-12-02 | 30 | 29 | 19 | 10 | 11 (DTG, HASKO_B, ITX, KGN, NDX1, PFS0, REACH, SCST, ...) |
| 2026-12-03 | 30 | 30 | 17 | 13 | 13 (AM, BWY, CRI, DB1, EYDAP, FCT, GXI, LDO, ...) |
| 2026-12-04 | 30 | 30 | 21 | 9 | 9 (AG1, CMP, DIE, GXI, IQMX, KGH, KNOS, PHO, ...) |
| 2026-12-07 | 30 | 30 | 18 | 12 | 12 (ATS, DBG, DFENS, DIG, ENA, IFX, JSW, KESKOB, ...) |
| 2026-12-08 | 30 | 30 | 18 | 12 | 12 (ACP, ANTIN, ATS, BO, BOKUS, CHG, OCDO, OHB, ...) |

**What the last column means.** These morning rows had a printed 08:00 ET move and no settled move in this view. Most fell below the settle pass's selection cut, and some may have been dropped by its reference-close gate. Their drift is unknown here, not zero.

## Every compared row

| Session | Ticker | Market | Move @08:00 | Settled | Δ (pp) | Path |
|---|---|---|---|---|---|---|
| 2026-11-11 | SENSO | finland | +4.33 | +11.19 | +6.86 | extended |
| 2026-11-11 | BICO | sweden | -30.12 | -32.15 | -2.03 | extended |
| 2026-11-11 | SOI | france | +9.92 | +11.93 | +2.01 | extended |
| 2026-11-11 | ENR | germany | +9.01 | +10.78 | +1.77 | extended |
| 2026-11-11 | CAF | spain | -10.19 | -11.87 | -1.68 | extended |
| 2026-11-11 | DRW3 | germany | +8.32 | +9.93 | +1.61 | extended |
| 2026-11-11 | AIXA | germany | +7.13 | +8.33 | +1.20 | extended |
| 2026-11-11 | BWE | norway | +4.87 | +5.75 | +0.88 | held |
| 2026-11-11 | FLS | denmark | +4.72 | +5.59 | +0.87 | held |
| 2026-11-11 | BESI | netherlands | +5.11 | +5.94 | +0.83 | held |
| 2026-11-11 | ATS | austria | +11.17 | +11.88 | +0.71 | held |
| 2026-11-11 | YPSN | switzerland | +4.26 | +4.92 | +0.66 | held |
| 2026-11-11 | TPRO | italy | +7.09 | +7.73 | +0.64 | held |
| 2026-11-11 | ERA | france | +6.87 | +7.43 | +0.56 | held |
| 2026-11-11 | FNM | sweden | +10.70 | +11.23 | +0.53 | held |
| 2026-11-11 | SIVE | sweden | +11.27 | +10.76 | -0.51 | held |
| 2026-11-11 | HNSA | sweden | +14.48 | +14.95 | +0.47 | held |
| 2026-11-11 | KOMPL | norway | +5.45 | +5.15 | -0.30 | held |
| 2026-11-11 | ASM | netherlands | +6.70 | +6.97 | +0.27 | held |
| 2026-11-11 | APR | norway | -12.79 | -12.53 | +0.26 | held |
| 2026-11-11 | DVL | poland | +5.00 | +5.00 | +0.00 | held |
| 2026-11-11 | GNS | poland | +12.23 | +12.23 | +0.00 | held |
| 2026-11-12 | OBCK | germany | -9.79 | -16.60 | -6.81 | extended |
| 2026-11-12 | STG | denmark | +9.33 | +13.73 | +4.40 | extended |
| 2026-11-12 | SUS | sweden | -8.18 | -10.83 | -2.65 | extended |
| 2026-11-12 | ENDUR | norway | +5.69 | +8.31 | +2.62 | extended |
| 2026-11-12 | MEKO | sweden | -16.38 | -18.81 | -2.43 | extended |
| 2026-11-12 | YSN | germany | -15.20 | -17.09 | -1.89 | extended |
| 2026-11-12 | MTHH | denmark | +12.11 | +10.45 | -1.66 | faded |
| 2026-11-12 | FG | sweden | +13.42 | +11.85 | -1.57 | faded |
| 2026-11-12 | EDV | uk | -6.93 | -8.46 | -1.53 | extended |
| 2026-11-12 | ALCE | switzerland | +7.21 | +5.95 | -1.26 | faded |
| 2026-11-12 | YPSN | switzerland | +4.35 | +5.60 | +1.25 | extended |
| 2026-11-12 | NORBT | norway | +12.95 | +14.11 | +1.16 | extended |
| 2026-11-12 | BITTI | finland | -4.20 | -4.93 | -0.73 | held |
| 2026-11-12 | FLS | denmark | -5.05 | -5.55 | -0.50 | held |
| 2026-11-12 | WAC | germany | -9.61 | -10.04 | -0.43 | held |
| 2026-11-12 | BRBY | uk | +8.42 | +8.01 | -0.41 | held |
| 2026-11-12 | ADEN | switzerland | +15.00 | +14.74 | -0.26 | held |
| 2026-11-12 | BME | uk | +20.84 | +20.93 | +0.09 | held |
| 2026-11-12 | SIVE | sweden | -8.33 | -8.39 | -0.06 | held |
| 2026-11-13 | ERA | france | -5.86 | -10.64 | -4.78 | extended |
| 2026-11-13 | HEM | sweden | -10.50 | -13.40 | -2.90 | extended |
| 2026-11-13 | CMB | italy | +9.30 | +6.64 | -2.66 | faded |
| 2026-11-13 | OHB | germany | -5.50 | -8.10 | -2.60 | extended |
| 2026-11-13 | S92 | germany | -5.64 | -8.23 | -2.59 | extended |
| 2026-11-13 | GENO | norway | -5.41 | -6.82 | -1.41 | extended |
| 2026-11-13 | WISE | uk | +6.41 | +7.68 | +1.27 | extended |
| 2026-11-13 | TOR | poland | -6.05 | -6.86 | -0.81 | held |
| 2026-11-13 | BOUV | norway | +4.52 | +5.30 | +0.78 | held |
| 2026-11-13 | BMAG | austria | -5.61 | -5.01 | +0.60 | held |
| 2026-11-13 | FCT | italy | -3.73 | -4.28 | -0.55 | held |
| 2026-11-13 | PAX | sweden | +7.52 | +8.00 | +0.48 | held |
| 2026-11-13 | ANA | spain | -7.62 | -7.98 | -0.36 | held |
| 2026-11-13 | ANE | spain | -7.17 | -6.89 | +0.28 | held |
| 2026-11-13 | CNA | uk | +3.59 | +3.81 | +0.22 | held |
| 2026-11-13 | AKAST | norway | -22.71 | -22.63 | +0.08 | held |
| 2026-11-13 | GRE | spain | -4.51 | -4.51 | +0.00 | held |
| 2026-11-16 | N91 | uk | -8.81 | -12.76 | -3.95 | extended |
| 2026-11-16 | ACT0 | germany | +4.60 | +7.76 | +3.16 | extended |
| 2026-11-16 | PLT | norway | +15.25 | +12.16 | -3.09 | faded |
| 2026-11-16 | HNSA | sweden | +8.77 | +5.81 | -2.96 | faded |
| 2026-11-16 | ATS | austria | -3.40 | -5.02 | -1.62 | extended |
| 2026-11-16 | CMB | italy | -4.23 | -5.60 | -1.37 | extended |
| 2026-11-16 | ACE | italy | -3.29 | -4.60 | -1.31 | extended |
| 2026-11-16 | ATT | poland | -4.18 | -5.47 | -1.29 | extended |
| 2026-11-16 | CTEK | sweden | +8.71 | +7.48 | -1.23 | faded |
| 2026-11-16 | S92 | germany | +6.45 | +5.30 | -1.15 | faded |
| 2026-11-16 | ADEN | switzerland | -3.75 | -4.74 | -0.99 | held |
| 2026-11-16 | GPW | poland | +4.75 | +5.45 | +0.70 | held |
| 2026-11-16 | SLR | spain | -4.83 | -5.40 | -0.57 | held |
| 2026-11-16 | VU | france | +5.93 | +5.40 | -0.53 | held |
| 2026-11-16 | CBF | poland | +3.17 | +3.43 | +0.26 | held |
| 2026-11-16 | BC8 | germany | -4.84 | -4.71 | +0.13 | held |
| 2026-11-17 | IDR | spain | -3.67 | -6.41 | -2.74 | extended |
| 2026-11-17 | IOS | germany | -3.26 | -5.60 | -2.34 | extended |
| 2026-11-17 | HEM | sweden | -5.00 | -6.98 | -1.98 | extended |
| 2026-11-17 | GOMX | sweden | -5.47 | -7.23 | -1.76 | extended |
| 2026-11-17 | NANO | france | -4.64 | -6.16 | -1.52 | extended |
| 2026-11-17 | XTB | poland | -16.30 | -17.52 | -1.22 | extended |
| 2026-11-17 | OVH | france | -5.52 | -6.73 | -1.21 | extended |
| 2026-11-17 | NORBT | norway | -4.36 | -5.55 | -1.19 | extended |
| 2026-11-17 | CBF | poland | +6.33 | +7.14 | +0.81 | held |
| 2026-11-17 | ZEAL | denmark | -3.54 | -4.25 | -0.71 | held |
| 2026-11-17 | CDR | poland | -5.16 | -5.70 | -0.54 | held |
| 2026-11-17 | RMS | france | -4.59 | -5.11 | -0.52 | held |
| 2026-11-17 | MONC | italy | -4.02 | -4.48 | -0.46 | held |
| 2026-11-17 | AVIO | italy | +15.32 | +14.90 | -0.42 | held |
| 2026-11-17 | GUBRA | denmark | -3.78 | -4.18 | -0.40 | held |
| 2026-11-17 | SFER | italy | -3.99 | -4.38 | -0.39 | held |
| 2026-11-17 | WWI | norway | +5.57 | +5.80 | +0.23 | held |
| 2026-11-17 | TECN | switzerland | -6.43 | -6.35 | +0.08 | held |
| 2026-11-18 | DAD | poland | -10.48 | -7.53 | +2.95 | faded |
| 2026-11-18 | HOC | uk | -5.52 | -8.36 | -2.84 | extended |
| 2026-11-18 | ANTO | uk | -5.20 | -7.85 | -2.65 | extended |
| 2026-11-18 | XPLRA | norway | -3.97 | -6.28 | -2.31 | extended |
| 2026-11-18 | VU | france | -4.22 | -5.86 | -1.64 | extended |
| 2026-11-18 | PEN | norway | -4.79 | -6.27 | -1.48 | extended |
| 2026-11-18 | KGH | poland | -4.88 | -6.09 | -1.21 | extended |
| 2026-11-18 | SMOP | norway | +5.70 | +4.56 | -1.14 | faded |
| 2026-11-18 | HEM | sweden | -5.75 | -6.49 | -0.74 | held |
| 2026-11-18 | HLUN_A | denmark | +5.19 | +4.50 | -0.69 | held |
| 2026-11-18 | SEYE | sweden | +8.75 | +9.39 | +0.64 | held |
| 2026-11-18 | ALO | france | -7.78 | -7.15 | +0.63 | held |
| 2026-11-18 | CTEC | uk | +9.97 | +9.40 | -0.57 | held |
| 2026-11-18 | IQMX | finland | +4.52 | +4.86 | +0.34 | held |
| 2026-11-18 | PRX | netherlands | -5.37 | -5.05 | +0.32 | held |
| 2026-11-19 | GRE | spain | -4.12 | -9.39 | -5.27 | extended |
| 2026-11-19 | SOI | france | +17.18 | +12.01 | -5.17 | faded |
| 2026-11-19 | TRUE_B | sweden | +7.45 | +12.41 | +4.96 | extended |
| 2026-11-19 | BAB | uk | +4.91 | +9.38 | +4.47 | extended |
| 2026-11-19 | NANO | france | +4.73 | +7.72 | +2.99 | extended |
| 2026-11-19 | ACT0 | germany | -3.99 | -6.26 | -2.27 | extended |
| 2026-11-19 | INVP | uk | -6.42 | -8.34 | -1.92 | extended |
| 2026-11-19 | IQMX | finland | +4.96 | +6.75 | +1.79 | extended |
| 2026-11-19 | FG | sweden | -7.81 | -6.84 | +0.97 | held |
| 2026-11-19 | BEAN | switzerland | +4.61 | +4.00 | -0.61 | held |
| 2026-11-19 | SSPG | uk | -5.07 | -5.65 | -0.58 | held |
| 2026-11-19 | OROX | italy | -14.47 | -15.01 | -0.54 | held |
| 2026-11-19 | FMM_B | sweden | +7.91 | +8.37 | +0.46 | held |
| 2026-11-19 | SLR | spain | -5.04 | -5.41 | -0.37 | held |
| 2026-11-19 | PHM | spain | -4.27 | -4.59 | -0.32 | held |
| 2026-11-19 | POS | austria | +4.64 | +4.95 | +0.31 | held |
| 2026-11-19 | ALO | france | -4.62 | -4.34 | +0.28 | held |
| 2026-11-19 | BETCO_DKK | denmark | -8.62 | -8.38 | +0.24 | held |
| 2026-11-20 | SIVE | sweden | -11.03 | -16.65 | -5.62 | extended |
| 2026-11-20 | ATS | austria | -10.53 | -14.47 | -3.94 | extended |
| 2026-11-20 | TPRO | italy | -5.86 | -9.31 | -3.45 | extended |
| 2026-11-20 | VK | france | -11.32 | -14.57 | -3.25 | extended |
| 2026-11-20 | ASML | netherlands | -6.15 | -9.33 | -3.18 | extended |
| 2026-11-20 | NOKIA | finland | -6.19 | -8.88 | -2.69 | extended |
| 2026-11-20 | CGEO | uk | -5.53 | -8.19 | -2.66 | extended |
| 2026-11-20 | SEL | poland | -5.90 | -7.99 | -2.09 | extended |
| 2026-11-20 | SOI | france | -10.00 | -11.85 | -1.85 | extended |
| 2026-11-20 | AIXA | germany | -7.75 | -9.50 | -1.75 | extended |
| 2026-11-20 | ASM | netherlands | -5.46 | -7.20 | -1.74 | extended |
| 2026-11-20 | AMS2 | austria | -7.09 | -8.11 | -1.02 | extended |
| 2026-11-20 | PKO | poland | -5.96 | -6.86 | -0.90 | held |
| 2026-11-20 | HUNT | norway | -10.33 | -9.67 | +0.66 | held |
| 2026-11-20 | SMG | switzerland | -7.63 | -7.79 | -0.16 | held |
| 2026-11-20 | G24 | germany | -7.97 | -8.03 | -0.06 | held |
| 2026-11-20 | JACK | norway | +7.67 | +7.67 | +0.00 | held |
| 2026-11-23 | SIVE | sweden | +11.92 | +18.58 | +6.66 | extended |
| 2026-11-23 | BESI | netherlands | +4.48 | +9.25 | +4.77 | extended |
| 2026-11-23 | JEN | germany | +8.55 | +13.32 | +4.77 | extended |
| 2026-11-23 | FRVIA | france | +5.79 | +10.52 | +4.73 | extended |
| 2026-11-23 | TPRO | italy | +4.18 | +8.75 | +4.57 | extended |
| 2026-11-23 | ASML | netherlands | +4.81 | +8.92 | +4.11 | extended |
| 2026-11-23 | CRNA | norway | +4.25 | +7.22 | +2.97 | extended |
| 2026-11-23 | HUNT | norway | +14.51 | +17.47 | +2.96 | extended |
| 2026-11-23 | MDATA | norway | +3.94 | +6.73 | +2.79 | extended |
| 2026-11-23 | BETCO_DKK | denmark | +5.62 | +7.23 | +1.61 | extended |
| 2026-11-23 | GL9 | ireland | -6.55 | -6.91 | -0.36 | held |
| 2026-11-24 | ATS | austria | -6.17 | -12.34 | -6.17 | extended |
| 2026-11-24 | VER | sweden | -7.01 | -12.99 | -5.98 | extended |
| 2026-11-24 | TPRO | italy | -4.65 | -10.09 | -5.44 | extended |
| 2026-11-24 | SZG | germany | -8.53 | -13.38 | -4.85 | extended |
| 2026-11-24 | BESI | netherlands | -4.71 | -8.79 | -4.08 | extended |
| 2026-11-24 | KGH | poland | -5.49 | -9.12 | -3.63 | extended |
| 2026-11-24 | NDA | germany | -11.66 | -14.97 | -3.31 | extended |
| 2026-11-24 | PRY | italy | -4.76 | -8.04 | -3.28 | extended |
| 2026-11-24 | SAN | france | +6.59 | +9.76 | +3.17 | extended |
| 2026-11-24 | SOI | france | -6.92 | -9.97 | -3.05 | extended |
| 2026-11-24 | NOD | norway | -4.72 | -6.67 | -1.95 | extended |
| 2026-11-24 | ANTO | uk | -6.12 | -8.05 | -1.93 | extended |
| 2026-11-24 | GENO | norway | -5.97 | -7.88 | -1.91 | extended |
| 2026-11-24 | HUNT | norway | +8.64 | +7.07 | -1.57 | faded |
| 2026-11-24 | TOM | norway | -7.80 | -8.77 | -0.97 | held |
| 2026-11-24 | TOR | poland | -6.17 | -6.64 | -0.47 | held |
| 2026-11-24 | EMEIS | france | +8.08 | +8.08 | +0.00 | held |
| 2026-11-24 | FNM | sweden | +7.51 | +7.51 | +0.00 | held |
| 2026-11-24 | MUR | poland | -9.35 | -9.35 | +0.00 | held |
| 2026-11-25 | AMS2 | austria | +15.59 | +7.98 | -7.61 | faded |
| 2026-11-25 | CCC | uk | -4.73 | -8.19 | -3.46 | extended |
| 2026-11-25 | RCO | france | +9.92 | +13.13 | +3.21 | extended |
| 2026-11-25 | SSIC | uk | -6.32 | -9.34 | -3.02 | extended |
| 2026-11-25 | JSW | poland | +4.91 | +7.41 | +2.50 | extended |
| 2026-11-25 | SMOP | norway | -4.81 | -7.04 | -2.23 | extended |
| 2026-11-25 | OCDO | uk | -11.95 | -9.96 | +1.99 | faded |
| 2026-11-25 | SECT_B | sweden | +9.82 | +11.70 | +1.88 | extended |
| 2026-11-25 | RBI | austria | -4.65 | -6.29 | -1.64 | extended |
| 2026-11-25 | ASMDEE_B | sweden | -6.00 | -7.61 | -1.61 | extended |
| 2026-11-25 | BIOA_B | sweden | +10.78 | +9.36 | -1.42 | faded |
| 2026-11-25 | IQMX | finland | +5.58 | +6.95 | +1.37 | extended |
| 2026-11-25 | WAF | germany | -6.01 | -6.61 | -0.60 | held |
| 2026-11-25 | SRAIL | switzerland | -9.16 | -8.57 | +0.59 | held |
| 2026-11-25 | PETS | uk | +9.03 | +9.57 | +0.54 | held |
| 2026-11-25 | BVI | france | +6.77 | +6.60 | -0.17 | held |
| 2026-11-27 | BMA | norway | +5.50 | -6.96 | -12.46 | reversed |
| 2026-11-27 | CRNA | norway | -6.82 | -10.68 | -3.86 | extended |
| 2026-11-27 | ELON | sweden | -11.80 | -14.75 | -2.95 | extended |
| 2026-11-27 | DESN | switzerland | +10.69 | +7.79 | -2.90 | faded |
| 2026-11-27 | SENSO | finland | +5.29 | +7.88 | +2.59 | extended |
| 2026-11-27 | SILEX | sweden | +9.00 | +10.93 | +1.93 | extended |
| 2026-11-27 | S92 | germany | +5.89 | +7.66 | +1.77 | extended |
| 2026-11-27 | DFENS | norway | +7.56 | +5.88 | -1.68 | faded |
| 2026-11-27 | BITTI | finland | +7.63 | +5.99 | -1.64 | faded |
| 2026-11-27 | DIA | poland | -6.92 | -8.40 | -1.48 | extended |
| 2026-11-27 | LMGAB | sweden | +10.63 | +12.08 | +1.45 | extended |
| 2026-11-27 | ELG | germany | +7.97 | +9.18 | +1.21 | extended |
| 2026-11-27 | FCT | italy | +6.77 | +5.72 | -1.05 | faded |
| 2026-11-27 | MDV | poland | +10.66 | +11.16 | +0.50 | held |
| 2026-11-27 | AMBU_B | denmark | +7.31 | +7.60 | +0.29 | held |
| 2026-11-27 | BEKB | belgium | +7.60 | +7.86 | +0.26 | held |
| 2026-11-27 | ATS | austria | +8.12 | +7.91 | -0.21 | held |
| 2026-11-27 | ENT | uk | +5.15 | +5.02 | -0.13 | held |
| 2026-11-27 | EXENS | france | +6.46 | +6.37 | -0.09 | held |
| 2026-11-27 | METSO | finland | +5.09 | +5.02 | -0.07 | held |
| 2026-11-27 | KOMPL | norway | +7.08 | +7.08 | +0.00 | held |
| 2026-11-30 | IQMX | finland | +4.58 | +16.57 | +11.99 | extended |
| 2026-11-30 | OVH | france | +4.32 | +9.69 | +5.37 | extended |
| 2026-11-30 | TOR | poland | +6.48 | +10.56 | +4.08 | extended |
| 2026-11-30 | HUNT | norway | +12.35 | +14.04 | +1.69 | extended |
| 2026-11-30 | PNOR | norway | +6.58 | +8.19 | +1.61 | extended |
| 2026-11-30 | BTRW | uk | -4.12 | -5.47 | -1.35 | extended |
| 2026-11-30 | PUIG | spain | +4.57 | +5.61 | +1.04 | extended |
| 2026-11-30 | TEP | france | -5.88 | -6.81 | -0.93 | held |
| 2026-11-30 | HEM | sweden | -9.63 | -10.51 | -0.88 | held |
| 2026-11-30 | AQUA | norway | -6.28 | -5.58 | +0.70 | held |
| 2026-11-30 | SENSO | finland | +4.50 | +4.90 | +0.40 | held |
| 2026-11-30 | VU | france | -5.93 | -6.32 | -0.39 | held |
| 2026-11-30 | LMGAB | sweden | +8.83 | +8.74 | -0.09 | held |
| 2026-12-01 | GXI | germany | +7.82 | +11.63 | +3.81 | extended |
| 2026-12-01 | ART | spain | +8.89 | +5.93 | -2.96 | faded |
| 2026-12-01 | LMGAB | sweden | -5.90 | -7.69 | -1.79 | extended |
| 2026-12-01 | KFAST_B | sweden | +8.54 | +6.78 | -1.76 | faded |
| 2026-12-01 | FLAT_B | sweden | -9.22 | -10.95 | -1.73 | extended |
| 2026-12-01 | HLUN_A | denmark | +14.41 | +12.86 | -1.55 | faded |
| 2026-12-01 | HLUN_B | denmark | +15.67 | +14.19 | -1.48 | faded |
| 2026-12-01 | S92 | germany | +4.85 | +6.19 | +1.34 | extended |
| 2026-12-01 | GRF | spain | -4.50 | -5.64 | -1.14 | extended |
| 2026-12-01 | VWS | denmark | +7.23 | +8.33 | +1.10 | extended |
| 2026-12-01 | ELI | belgium | +6.64 | +5.58 | -1.06 | faded |
| 2026-12-01 | NWG | poland | +8.38 | +9.38 | +1.00 | held |
| 2026-12-01 | EMG | uk | -5.59 | -6.44 | -0.85 | held |
| 2026-12-01 | DBG | france | +5.75 | +6.57 | +0.82 | held |
| 2026-12-01 | MDATA | norway | +12.20 | +11.61 | -0.59 | held |
| 2026-12-01 | GN | denmark | +6.67 | +7.21 | +0.54 | held |
| 2026-12-01 | APR | norway | -6.94 | -7.46 | -0.52 | held |
| 2026-12-01 | ENA | poland | +5.26 | +5.65 | +0.39 | held |
| 2026-12-01 | MGN | norway | +8.10 | +8.37 | +0.27 | held |
| 2026-12-01 | DEC | france | -5.04 | -4.97 | +0.07 | held |
| 2026-12-01 | PGE | poland | +5.57 | +5.63 | +0.06 | held |
| 2026-12-01 | PNN | uk | +5.15 | +5.15 | +0.00 | held |
| 2026-12-01 | WAF | germany | +5.78 | +5.78 | +0.00 | held |
| 2026-12-02 | ERA | france | -10.86 | -7.95 | +2.91 | faded |
| 2026-12-02 | EXENS | france | +13.21 | +16.08 | +2.87 | extended |
| 2026-12-02 | SIVE | sweden | -7.82 | -10.08 | -2.26 | extended |
| 2026-12-02 | IQMX | finland | -5.76 | -4.32 | +1.44 | faded |
| 2026-12-02 | BKG | uk | -11.55 | -10.14 | +1.41 | faded |
| 2026-12-02 | AERO | switzerland | +5.86 | +7.21 | +1.35 | extended |
| 2026-12-02 | GRF | spain | -10.26 | -9.17 | +1.09 | faded |
| 2026-12-02 | NWG | poland | +5.37 | +4.34 | -1.03 | faded |
| 2026-12-02 | ORSTED | denmark | +5.92 | +4.92 | -1.00 | held |
| 2026-12-02 | PCELL | sweden | +15.94 | +16.85 | +0.91 | held |
| 2026-12-02 | XTB | poland | +5.72 | +6.45 | +0.73 | held |
| 2026-12-02 | AZT | norway | +7.35 | +7.84 | +0.49 | held |
| 2026-12-02 | GRE | spain | +5.96 | +6.35 | +0.39 | held |
| 2026-12-02 | HAG | germany | +4.46 | +4.84 | +0.38 | held |
| 2026-12-02 | FAN | uk | -4.35 | -4.67 | -0.32 | held |
| 2026-12-02 | VIL | france | +4.15 | +4.39 | +0.24 | held |
| 2026-12-02 | PUUILO | finland | -5.29 | -5.52 | -0.23 | held |
| 2026-12-02 | SCATC | norway | +6.75 | +6.92 | +0.17 | held |
| 2026-12-02 | BEWI | norway | -7.41 | -7.41 | +0.00 | held |
| 2026-12-03 | HLUN_A | denmark | +4.01 | +8.32 | +4.31 | extended |
| 2026-12-03 | YUBICO | sweden | +18.46 | +22.73 | +4.27 | extended |
| 2026-12-03 | ZAP | norway | +4.34 | +8.01 | +3.67 | extended |
| 2026-12-03 | IQMX | finland | +3.83 | +6.65 | +2.82 | extended |
| 2026-12-03 | HLUN_B | denmark | +4.29 | +7.03 | +2.74 | extended |
| 2026-12-03 | CLAV | sweden | +5.56 | +8.02 | +2.46 | extended |
| 2026-12-03 | UMI | belgium | +5.86 | +7.48 | +1.62 | extended |
| 2026-12-03 | MONY | uk | +9.16 | +10.72 | +1.56 | extended |
| 2026-12-03 | HO | france | +6.29 | +4.91 | -1.38 | faded |
| 2026-12-03 | EMEIS | france | -3.79 | -5.00 | -1.21 | extended |
| 2026-12-03 | CMP | poland | +6.34 | +5.73 | -0.61 | held |
| 2026-12-03 | BRE | italy | +4.18 | +4.73 | +0.55 | held |
| 2026-12-03 | YSN | germany | +14.84 | +15.35 | +0.51 | held |
| 2026-12-03 | JMT | portugal | -5.26 | -4.76 | +0.50 | held |
| 2026-12-03 | XTB | poland | -6.30 | -6.47 | -0.17 | held |
| 2026-12-03 | N91 | uk | -4.91 | -4.97 | -0.06 | held |
| 2026-12-03 | AXVIK | sweden | +7.90 | +7.90 | +0.00 | held |
| 2026-12-04 | IG | denmark | +7.05 | +4.75 | -2.30 | faded |
| 2026-12-04 | ART | spain | -3.74 | -5.78 | -2.04 | extended |
| 2026-12-04 | VITR | sweden | +5.22 | +7.11 | +1.89 | extended |
| 2026-12-04 | CYNCA | sweden | +7.04 | +8.32 | +1.28 | extended |
| 2026-12-04 | DFENS | norway | +4.87 | +5.99 | +1.12 | extended |
| 2026-12-04 | RHM | germany | +3.48 | +4.55 | +1.07 | extended |
| 2026-12-04 | REL | uk | +3.52 | +4.58 | +1.06 | extended |
| 2026-12-04 | NRC | norway | +6.77 | +5.73 | -1.04 | faded |
| 2026-12-04 | CLAS_B | sweden | +6.14 | +7.12 | +0.98 | held |
| 2026-12-04 | ATS | austria | -5.20 | -5.91 | -0.71 | held |
| 2026-12-04 | NOKIA | finland | -5.39 | -4.69 | +0.70 | held |
| 2026-12-04 | ACP | poland | +5.05 | +5.69 | +0.64 | held |
| 2026-12-04 | DBG | france | +5.74 | +5.11 | -0.63 | held |
| 2026-12-04 | SOI | france | -5.86 | -5.23 | +0.63 | held |
| 2026-12-04 | AJB | uk | +3.85 | +4.44 | +0.59 | held |
| 2026-12-04 | ASM | netherlands | -3.95 | -4.52 | -0.57 | held |
| 2026-12-04 | APR | norway | +4.42 | +4.97 | +0.55 | held |
| 2026-12-04 | ABVX | france | -5.37 | -5.81 | -0.44 | held |
| 2026-12-04 | SENSO | finland | +5.89 | +6.16 | +0.27 | held |
| 2026-12-04 | SREN | switzerland | -5.54 | -5.77 | -0.23 | held |
| 2026-12-04 | WAF | germany | -4.50 | -4.68 | -0.18 | held |
| 2026-12-07 | IQMX | finland | +7.80 | +4.86 | -2.94 | faded |
| 2026-12-07 | GMAB | denmark | -6.42 | -9.34 | -2.92 | extended |
| 2026-12-07 | APR | norway | +3.42 | +5.26 | +1.84 | extended |
| 2026-12-07 | ABVX | france | -4.16 | -5.97 | -1.81 | extended |
| 2026-12-07 | VWS | denmark | -16.89 | -18.50 | -1.61 | extended |
| 2026-12-07 | CLAV | sweden | +8.32 | +6.95 | -1.37 | faded |
| 2026-12-07 | VONN | switzerland | -5.22 | -3.97 | +1.25 | faded |
| 2026-12-07 | GUBRA | denmark | -3.91 | -5.13 | -1.22 | extended |
| 2026-12-07 | PFD | uk | +4.74 | +4.11 | -0.63 | held |
| 2026-12-07 | ENEA | sweden | +10.66 | +10.12 | -0.54 | held |
| 2026-12-07 | GRE | spain | -3.98 | -4.50 | -0.52 | held |
| 2026-12-07 | R3NK | germany | -5.89 | -6.37 | -0.48 | held |
| 2026-12-07 | AZT | norway | +9.50 | +9.95 | +0.45 | held |
| 2026-12-07 | TPRO | italy | -3.49 | -3.91 | -0.42 | held |
| 2026-12-07 | BITTI | finland | -5.07 | -5.45 | -0.38 | held |
| 2026-12-07 | HNSA | sweden | -20.78 | -21.08 | -0.30 | held |
| 2026-12-07 | VPK | netherlands | +4.20 | +4.29 | +0.09 | held |
| 2026-12-07 | GNS | poland | -5.14 | -5.14 | +0.00 | held |
| 2026-12-08 | GIL | germany | -5.06 | -13.56 | -8.50 | extended |
| 2026-12-08 | RUSTA | sweden | +9.48 | +16.75 | +7.27 | extended |
| 2026-12-08 | GAW | uk | -5.43 | -10.57 | -5.14 | extended |
| 2026-12-08 | MDV | poland | -4.74 | -9.58 | -4.84 | extended |
| 2026-12-08 | SENSO | finland | +5.76 | +9.94 | +4.18 | extended |
| 2026-12-08 | HUNT | norway | +4.56 | +8.20 | +3.64 | extended |
| 2026-12-08 | TKA | germany | -7.34 | -10.86 | -3.52 | extended |
| 2026-12-08 | AMBU_B | denmark | -4.60 | -7.63 | -3.03 | extended |
| 2026-12-08 | DUE | germany | -14.23 | -16.30 | -2.07 | extended |
| 2026-12-08 | IQMX | finland | -8.70 | -10.18 | -1.48 | extended |
| 2026-12-08 | IDEX | norway | -10.58 | -9.49 | +1.09 | faded |
| 2026-12-08 | SSPG | uk | -14.32 | -13.31 | +1.01 | faded |
| 2026-12-08 | XPLRA | norway | +5.82 | +6.63 | +0.81 | held |
| 2026-12-08 | BITTI | finland | -4.16 | -3.62 | +0.54 | held |
| 2026-12-08 | MMT | france | +4.92 | +4.41 | -0.51 | held |
| 2026-12-08 | BEKB | belgium | +7.15 | +6.92 | -0.23 | held |
| 2026-12-08 | ECH | poland | -7.64 | -7.64 | +0.00 | held |
| 2026-12-08 | RUG | sweden | +7.71 | +7.71 | +0.00 | held |

## Method & caveats

| Field | Value |
|---|---|
| Drift | `Chg %` (settled) minus `Move @08:00`, recomputed from the two moves |
| Drift line | 1pp - the line the scanner's own settle summary uses |
| Paths | held ≤ 1pp; otherwise reversed (sign change), extended (further from zero), faded (back toward zero) |
| Median | the true median; the artifact prints the upper-middle value |
| Readable market | at least 5 compared rows |
| Not covered | the US rows (open at 12:15 ET), and the ASX and APAC/Gulf rows (already settled at 08:00 ET) |

## Source health

| Session | Settled file | Settled table | Morning file | Δ disagreements |
|---|---|---|---|---|
| 2026-11-11 | `earnings/2026-11-11-reactions-settled.md` | found | found | 0 |
| 2026-11-12 | `earnings/2026-11-12-reactions-settled.md` | found | found | 0 |
| 2026-11-13 | `earnings/2026-11-13-reactions-settled.md` | found | found | 0 |
| 2026-11-16 | `earnings/2026-11-16-reactions-settled.md` | found | found | 0 |
| 2026-11-17 | `earnings/2026-11-17-reactions-settled.md` | found | found | 0 |
| 2026-11-18 | `earnings/2026-11-18-reactions-settled.md` | found | found | 0 |
| 2026-11-19 | `earnings/2026-11-19-reactions-settled.md` | found | found | 0 |
| 2026-11-20 | `earnings/2026-11-20-reactions-settled.md` | found | found | 0 |
| 2026-11-23 | `earnings/2026-11-23-reactions-settled.md` | found | found | 0 |
| 2026-11-24 | `earnings/2026-11-24-reactions-settled.md` | found | found | 0 |
| 2026-11-25 | `earnings/2026-11-25-reactions-settled.md` | found | found | 0 |
| 2026-11-27 | `earnings/2026-11-27-reactions-settled.md` | found | found | 0 |
| 2026-11-30 | `earnings/2026-11-30-reactions-settled.md` | found | found | 0 |
| 2026-12-01 | `earnings/2026-12-01-reactions-settled.md` | found | found | 0 |
| 2026-12-02 | `earnings/2026-12-02-reactions-settled.md` | found | found | 0 |
| 2026-12-03 | `earnings/2026-12-03-reactions-settled.md` | found | found | 0 |
| 2026-12-04 | `earnings/2026-12-04-reactions-settled.md` | found | found | 0 |
| 2026-12-07 | `earnings/2026-12-07-reactions-settled.md` | found | found | 0 |
| 2026-12-08 | `earnings/2026-12-08-reactions-settled.md` | found | found | 0 |

