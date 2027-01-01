# Settle drift — how far the 08:00 ET EU/UK move travelled by the close

**Source:** derived read of `earnings/<date>-reactions-settled.md` (the 12:15 ET settlement pass) and the morning `earnings/<date>-reactions.md`; no source file is modified · **Built:** 2027-01-01 · **Covers:** 35 settle session(s), 2026-11-11 → 2026-12-31; 605 compared row(s) · read-only

> **Read this before the tables.**
>
> 1. **The comparison only covers rows that are in BOTH tables, and that set is
>    biased.** The settle pass re-selects its rows by the SETTLED move, so a morning
>    row whose reaction faded below the cut is not republished and its drift is never
>    measured: **362 of 967 morning EU/UK row(s) (37%) were not in the settled table.**
>    The measured drift therefore UNDERSTATES fading. 383 settled row(s) grew into the
>    table with no morning move and are not compared either.
> 2. **Small sample.** 35 session(s). A per-market figure with fewer than 5 rows
>    is printed but marked *too few to read* - one large mover sets its median.
> 3. **Descriptive only.** `held`, `extended`, `faded` and `reversed` describe the
>    path between two prints. Nothing here is a direction, a size or a recommendation.

## Summary — every session pooled

| Sessions | Compared rows | Median abs drift (pp) | Max (pp) | Rows > 1pp | Held / extended / faded / reversed |
|---|---|---|---|---|---|
| 35 | 605 | 0.97 | 12.46 | 296 (48.9%) | 309 / 229 / 65 / 2 |

**What this shows.** Of the 605 EU/UK rows that appear in both the 08:00 ET scan and the 12:15 ET settle pass, 296 (48.9%) ended more than 1pp away from the move the morning artifact printed. Of those, 229 extended, 65 faded and 2 reversed. The morning EU/UK move is a snapshot, and this is how far the snapshot was from the session's result.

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
| 2026-12-09 | 12 | 1.39 | 1.40 | 6.91 | 8 (67%) | 4 / 5 / 3 / 0 | 2026-12-03.1 |
| 2026-12-10 | 16 | 1.01 | 1.08 | 8.72 | 8 (50%) | 8 / 6 / 2 / 0 | 2026-12-09.1 |
| 2026-12-11 | 17 | 1.78 | 1.78 | 4.05 | 12 (71%) | 5 / 11 / 1 / 0 | 2026-12-09.1 |
| 2026-12-14 | 21 | 1.04 | 1.04 | 10.87 | 11 (52%) | 10 / 8 / 3 / 0 | 2026-12-09.1 |
| 2026-12-15 | 14 | 1.58 | 1.76 | 6.44 | 10 (71%) | 4 / 6 / 4 / 0 | 2026-12-09.1 |
| 2026-12-16 | 16 | 1.27 | 1.41 | 4.19 | 10 (62%) | 6 / 7 / 3 / 0 | 2026-12-09.1 |
| 2026-12-17 | 21 | 0.79 | 0.79 | 3.87 | 6 (29%) | 15 / 4 / 2 / 0 | 2026-12-09.1 |
| 2026-12-18 | 14 | 0.97 | 1.03 | 3.98 | 7 (50%) | 7 / 7 / 0 / 0 | 2026-12-09.1 |
| 2026-12-21 | 21 | 1.18 | 1.18 | 5.23 | 12 (57%) | 9 / 6 / 6 / 0 | 2026-12-09.1 |
| 2026-12-22 | 20 | 0.68 | 0.74 | 8.32 | 8 (40%) | 12 / 5 / 2 / 1 | 2026-12-09.1 |
| 2026-12-23 | 16 | 0.77 | 0.85 | 2.75 | 7 (44%) | 9 / 7 / 0 / 0 | 2026-12-23.1 |
| 2026-12-24 | 29 | 0.00 | 0.00 | 0.68 | 0 (0%) | 29 / 0 / 0 / 0 | 2026-12-24.1 |
| 2026-12-28 | 4 | 0.00 | 0.00 | 0.00 | 0 (0%) | 4 / 0 / 0 / 0 | 2026-12-27.1 |
| 2026-12-29 | 15 | 1.59 | 1.59 | 3.83 | 8 (53%) | 7 / 7 / 1 / 0 | 2026-12-27.1 |
| 2026-12-30 | 11 | 0.58 | 0.58 | 2.51 | 4 (36%) | 7 / 3 / 1 / 0 | 2026-12-27.1 |
| 2026-12-31 | 20 | 0.00 | 0.00 | 0.00 | 0 (0%) | 20 / 0 / 0 / 0 | 2026-12-27.1 |

**How to read it.** The *Artifact's median* is the figure the settle pass printed in its own `scan_to_settle` line. It takes the upper-middle value on an even count, while this view takes the true median, so the two can differ by a few hundredths on an even count; a larger gap would mean the two read different rows. A session-to-session swing in the median is not, on its own, a trend: each session has 15-25 compared rows.

## By market — every session pooled

| Market | Compared | Median abs drift (pp) | Max (pp) | Rows > 1pp | Held / ext / faded / rev | Readable? |
|---|---|---|---|---|---|---|
| sweden | 86 | 1.37 | 7.27 | 52 (60%) | 34 / 37 / 15 / 0 | yes |
| norway | 84 | 1.04 | 12.46 | 44 (52%) | 40 / 34 / 9 / 1 | yes |
| poland | 64 | 0.80 | 4.84 | 26 (41%) | 38 / 21 / 5 / 0 | yes |
| uk | 63 | 0.85 | 5.23 | 28 (44%) | 35 / 20 / 8 / 0 | yes |
| germany | 62 | 1.38 | 8.72 | 38 (61%) | 24 / 32 / 6 / 0 | yes |
| france | 58 | 1.07 | 6.44 | 29 (50%) | 29 / 24 / 5 / 0 | yes |
| denmark | 29 | 1.43 | 4.40 | 17 (59%) | 12 / 12 / 5 / 0 | yes |
| finland | 29 | 1.44 | 11.99 | 17 (59%) | 12 / 13 / 3 / 1 | yes |
| italy | 28 | 0.74 | 5.44 | 9 (32%) | 19 / 7 / 2 / 0 | yes |
| spain | 25 | 0.52 | 5.27 | 10 (40%) | 15 / 8 / 2 / 0 | yes |
| switzerland | 20 | 0.62 | 3.04 | 6 (30%) | 14 / 3 / 3 / 0 | yes |
| austria | 16 | 1.16 | 7.61 | 9 (56%) | 7 / 8 / 1 / 0 | yes |
| netherlands | 15 | 0.72 | 4.77 | 5 (33%) | 10 / 5 / 0 / 0 | yes |
| greece | 12 | 0.61 | 1.65 | 2 (17%) | 10 / 2 / 0 / 0 | yes |
| belgium | 9 | 0.34 | 1.62 | 2 (22%) | 7 / 1 / 1 / 0 | yes |
| portugal | 3 | 0.72 | 1.51 | 1 (33%) | 2 / 1 / 0 / 0 | too few to read |
| ireland | 2 | 1.43 | 2.51 | 1 (50%) | 1 / 1 / 0 / 0 | too few to read |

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
| 2026-12-09 | 30 | 30 | 12 | 18 | 18 (ABVX, ASM, CAF, COLUM, CPS, DFENS, GSF, IQMX, ...) |
| 2026-12-10 | 29 | 30 | 16 | 14 | 13 (AF, BYGGP, CAP, CPS, EVD, HUNT, NESTE, NGS, ...) |
| 2026-12-11 | 29 | 30 | 17 | 13 | 12 (AZE, BDB, CMBT, DNO, FLERIE, MICC, OVH, OVS, ...) |
| 2026-12-14 | 30 | 30 | 21 | 9 | 9 (AMP, CLAV, DFENS, FRAS, LUVE, METK, MRB, PPC, ...) |
| 2026-12-15 | 26 | 29 | 14 | 15 | 12 (ACX, ADEN, GXI, KOMPL, LLOY, MBK, MRB, PKO, ...) |
| 2026-12-16 | 29 | 29 | 16 | 13 | 13 (ATS, BNP, DVYSR, EL, HAS, HLUN_B, HMS, IFX, ...) |
| 2026-12-17 | 30 | 30 | 21 | 9 | 9 (BO, ELG, EVN, HUBN, NANEXA, OPTIMA, PRY, SMDS, ...) |
| 2026-12-18 | 29 | 30 | 14 | 16 | 15 (AG1, ATS, ATT, CAP, DNORD, EYDAP, FLERIE, GBF, ...) |
| 2026-12-21 | 29 | 30 | 21 | 9 | 8 (ALLEI, BICO, DTG, ENRGY, FCT, MBK, PRX, VOE) |
| 2026-12-22 | 30 | 30 | 20 | 10 | 10 (AKTR, ASM, ASML, AZM, BAMI, BEKB, BONEX, ROVI, ...) |
| 2026-12-23 | 29 | 29 | 16 | 13 | 13 (AAL, CLA_B, DEZ, ENR, ERA, HOME, MDV, METK, ...) |
| 2026-12-24 | 30 | 30 | 29 | 1 | 1 (ENO) |
| 2026-12-28 | 4 | 4 | 4 | 0 | 0 |
| 2026-12-29 | 21 | 26 | 15 | 11 | 6 (CHEF, EOLU_B, FIA1S, MIL, NANO, XTB) |
| 2026-12-30 | 17 | 27 | 11 | 16 | 6 (KER, ODFB, PHO, RPI, SENSO, SSIC) |
| 2026-12-31 | 21 | 21 | 20 | 1 | 1 (AKTR) |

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
| 2026-12-09 | GIL | germany | -13.83 | -20.74 | -6.91 | extended |
| 2026-12-09 | TUI1 | germany | +11.31 | +9.25 | -2.06 | faded |
| 2026-12-09 | NEX | france | -22.54 | -20.61 | +1.93 | faded |
| 2026-12-09 | HLUN_A | denmark | +3.58 | +5.44 | +1.86 | extended |
| 2026-12-09 | ATRLJ_B | sweden | +6.47 | +7.93 | +1.46 | extended |
| 2026-12-09 | PDX | sweden | -4.75 | -6.15 | -1.40 | extended |
| 2026-12-09 | IHP | uk | +7.51 | +8.88 | +1.37 | extended |
| 2026-12-09 | KMAR | norway | +6.07 | +5.03 | -1.04 | faded |
| 2026-12-09 | MRO | uk | +22.55 | +21.92 | -0.63 | held |
| 2026-12-09 | NANO | france | -5.64 | -5.38 | +0.26 | held |
| 2026-12-09 | SAX | germany | +7.21 | +6.97 | -0.24 | held |
| 2026-12-09 | PKN | poland | -5.07 | -5.24 | -0.17 | held |
| 2026-12-10 | GIL | germany | -4.70 | -13.42 | -8.72 | extended |
| 2026-12-10 | AKER | norway | -5.09 | -7.45 | -2.36 | extended |
| 2026-12-10 | LXS | germany | -3.46 | -5.14 | -1.68 | extended |
| 2026-12-10 | FRAS | uk | +6.74 | +5.18 | -1.56 | faded |
| 2026-12-10 | INVP | uk | -4.20 | -5.66 | -1.46 | extended |
| 2026-12-10 | SF | sweden | +10.42 | +9.03 | -1.39 | faded |
| 2026-12-10 | MDV | poland | -3.60 | -4.68 | -1.08 | extended |
| 2026-12-10 | PUUILO | finland | +4.22 | +5.30 | +1.08 | extended |
| 2026-12-10 | NCOD | norway | -3.72 | -4.65 | -0.93 | held |
| 2026-12-10 | NEX | france | +4.26 | +5.07 | +0.81 | held |
| 2026-12-10 | BFG | italy | +5.84 | +6.60 | +0.76 | held |
| 2026-12-10 | OVS | italy | -6.93 | -7.69 | -0.76 | held |
| 2026-12-10 | PGE | poland | -3.53 | -4.19 | -0.66 | held |
| 2026-12-10 | DAE | switzerland | -3.99 | -4.61 | -0.62 | held |
| 2026-12-10 | XVIVO | sweden | -5.73 | -6.16 | -0.43 | held |
| 2026-12-10 | ATS | austria | +4.32 | +4.13 | -0.19 | held |
| 2026-12-11 | KRU | poland | +2.65 | +6.70 | +4.05 | extended |
| 2026-12-11 | VOLCAR_B | sweden | -8.76 | -4.91 | +3.85 | faded |
| 2026-12-11 | WIZZ | uk | +5.28 | +8.70 | +3.42 | extended |
| 2026-12-11 | FIA1S | finland | +5.63 | +8.66 | +3.03 | extended |
| 2026-12-11 | AF | france | +4.22 | +7.23 | +3.01 | extended |
| 2026-12-11 | RYA | ireland | +4.83 | +7.34 | +2.51 | extended |
| 2026-12-11 | TGS | norway | -5.31 | -7.37 | -2.06 | extended |
| 2026-12-11 | OKEA | norway | -5.28 | -7.14 | -1.86 | extended |
| 2026-12-11 | VAR | norway | -4.69 | -6.47 | -1.78 | extended |
| 2026-12-11 | DNORD | denmark | -4.19 | -5.62 | -1.43 | extended |
| 2026-12-11 | ITH | uk | -4.85 | -6.27 | -1.42 | extended |
| 2026-12-11 | OMV | austria | -4.01 | -5.38 | -1.37 | extended |
| 2026-12-11 | AGN | netherlands | -4.33 | -5.05 | -0.72 | held |
| 2026-12-11 | GALP | portugal | -3.95 | -4.67 | -0.72 | held |
| 2026-12-11 | FRAS | uk | +5.03 | +5.64 | +0.61 | held |
| 2026-12-11 | MAU | france | -5.39 | -5.78 | -0.39 | held |
| 2026-12-11 | ETE | greece | -4.29 | -4.61 | -0.32 | held |
| 2026-12-14 | IQMX | finland | +19.69 | +30.56 | +10.87 | extended |
| 2026-12-14 | HEM | sweden | +9.52 | +6.15 | -3.37 | faded |
| 2026-12-14 | SENS | switzerland | +5.95 | +8.99 | +3.04 | extended |
| 2026-12-14 | OPL | poland | +5.24 | +8.11 | +2.87 | extended |
| 2026-12-14 | PUM | germany | -12.76 | -14.50 | -1.74 | extended |
| 2026-12-14 | PXM | poland | +8.04 | +9.67 | +1.63 | extended |
| 2026-12-14 | A3M | spain | -15.32 | -16.75 | -1.43 | extended |
| 2026-12-14 | BTS_B | sweden | +13.52 | +14.77 | +1.25 | extended |
| 2026-12-14 | YSN | germany | +10.68 | +11.84 | +1.16 | extended |
| 2026-12-14 | GXI | germany | +6.69 | +5.64 | -1.05 | faded |
| 2026-12-14 | DYVOX | sweden | +7.09 | +6.05 | -1.04 | faded |
| 2026-12-14 | EYDAP | greece | -6.13 | -5.16 | +0.97 | held |
| 2026-12-14 | ZEG | uk | +4.58 | +5.54 | +0.96 | held |
| 2026-12-14 | AKTR | greece | -5.71 | -6.46 | -0.75 | held |
| 2026-12-14 | ARG | france | -14.08 | -14.65 | -0.57 | held |
| 2026-12-14 | TITC | belgium | -5.90 | -5.45 | +0.45 | held |
| 2026-12-14 | PHM | spain | -5.31 | -5.68 | -0.37 | held |
| 2026-12-14 | CENER | belgium | -6.49 | -6.83 | -0.34 | held |
| 2026-12-14 | IWS | norway | +6.31 | +6.62 | +0.31 | held |
| 2026-12-14 | GIL | germany | -6.95 | -6.95 | +0.00 | held |
| 2026-12-14 | GPP | poland | +6.95 | +6.95 | +0.00 | held |
| 2026-12-15 | ABVX | france | +4.72 | +11.16 | +6.44 | extended |
| 2026-12-15 | HUNT | norway | +6.90 | +10.56 | +3.66 | extended |
| 2026-12-15 | FLS | denmark | -3.65 | -6.08 | -2.43 | extended |
| 2026-12-15 | SUS | sweden | +5.03 | +7.23 | +2.20 | extended |
| 2026-12-15 | LYKO_A | sweden | +6.12 | +8.22 | +2.10 | extended |
| 2026-12-15 | AUTO | norway | +7.99 | +6.10 | -1.89 | faded |
| 2026-12-15 | SOI | france | -6.68 | -4.92 | +1.76 | faded |
| 2026-12-15 | HEI | germany | -5.71 | -7.12 | -1.41 | extended |
| 2026-12-15 | SECARE | sweden | -17.46 | -16.10 | +1.36 | faded |
| 2026-12-15 | DFENS | norway | +9.68 | +8.39 | -1.29 | faded |
| 2026-12-15 | PGHN | switzerland | -5.15 | -4.23 | +0.92 | held |
| 2026-12-15 | SENSO | finland | +5.61 | +6.17 | +0.56 | held |
| 2026-12-15 | RAND | netherlands | +4.13 | +4.37 | +0.24 | held |
| 2026-12-15 | HOLN | switzerland | -4.82 | -4.63 | +0.19 | held |
| 2026-12-16 | KTY | poland | -8.63 | -12.82 | -4.19 | extended |
| 2026-12-16 | VWS | denmark | +8.11 | +5.01 | -3.10 | faded |
| 2026-12-16 | BC | italy | -6.05 | -8.93 | -2.88 | extended |
| 2026-12-16 | MIL | poland | -4.88 | -7.33 | -2.45 | extended |
| 2026-12-16 | RSW | uk | +14.21 | +12.11 | -2.10 | faded |
| 2026-12-16 | GIL | germany | -6.50 | -8.54 | -2.04 | extended |
| 2026-12-16 | FRVIA | france | -9.61 | -11.26 | -1.65 | extended |
| 2026-12-16 | TKMS | germany | -5.30 | -6.71 | -1.41 | extended |
| 2026-12-16 | HEM | sweden | -7.71 | -6.57 | +1.14 | faded |
| 2026-12-16 | ABSO | sweden | +28.96 | +30.05 | +1.09 | extended |
| 2026-12-16 | NGS | norway | +6.71 | +5.81 | -0.90 | held |
| 2026-12-16 | BRBY | uk | -3.57 | -4.37 | -0.80 | held |
| 2026-12-16 | MDV | poland | -7.76 | -7.22 | +0.54 | held |
| 2026-12-16 | COLR | belgium | -4.20 | -3.68 | +0.52 | held |
| 2026-12-16 | HUNT | norway | +7.80 | +7.99 | +0.19 | held |
| 2026-12-16 | KCC | norway | -5.37 | -5.37 | +0.00 | held |
| 2026-12-17 | SOI | france | +7.38 | +11.25 | +3.87 | extended |
| 2026-12-17 | ATS | austria | +5.77 | +8.27 | +2.50 | extended |
| 2026-12-17 | AQ | sweden | +8.76 | +10.67 | +1.91 | extended |
| 2026-12-17 | WAS | poland | +16.82 | +15.45 | -1.37 | faded |
| 2026-12-17 | ONT | uk | +10.85 | +9.70 | -1.15 | faded |
| 2026-12-17 | KTY | poland | +4.44 | +5.46 | +1.02 | extended |
| 2026-12-17 | BESI | netherlands | +5.54 | +6.53 | +0.99 | held |
| 2026-12-17 | TPRO | italy | +8.79 | +9.77 | +0.98 | held |
| 2026-12-17 | RPI | uk | +7.04 | +8.00 | +0.96 | held |
| 2026-12-17 | CURY | uk | -12.81 | -13.67 | -0.86 | held |
| 2026-12-17 | PXM | poland | +5.86 | +6.65 | +0.79 | held |
| 2026-12-17 | ELPE | greece | +5.43 | +6.14 | +0.71 | held |
| 2026-12-17 | SIVE | sweden | +15.13 | +15.54 | +0.41 | held |
| 2026-12-17 | IQMX | finland | +8.85 | +9.20 | +0.35 | held |
| 2026-12-17 | WAF | germany | +7.10 | +7.41 | +0.31 | held |
| 2026-12-17 | MYCR | sweden | +6.69 | +6.96 | +0.27 | held |
| 2026-12-17 | AIXA | germany | +6.18 | +6.42 | +0.24 | held |
| 2026-12-17 | HUNT | norway | +5.60 | +5.78 | +0.18 | held |
| 2026-12-17 | PFS0 | germany | +7.53 | +7.37 | -0.16 | held |
| 2026-12-17 | VRC | poland | +7.10 | +7.25 | +0.15 | held |
| 2026-12-17 | ASM | netherlands | +7.26 | +7.23 | -0.03 | held |
| 2026-12-18 | NANO | france | -30.68 | -34.66 | -3.98 | extended |
| 2026-12-18 | CLAV | sweden | +7.14 | +10.64 | +3.50 | extended |
| 2026-12-18 | TKMS | germany | +5.37 | +7.54 | +2.17 | extended |
| 2026-12-18 | VU | france | +6.91 | +8.47 | +1.56 | extended |
| 2026-12-18 | CMP | poland | -3.61 | -5.08 | -1.47 | extended |
| 2026-12-18 | RBW | poland | -3.66 | -4.91 | -1.25 | extended |
| 2026-12-18 | JAREN | norway | -4.48 | -5.51 | -1.03 | extended |
| 2026-12-18 | OVS | italy | +3.43 | +4.34 | +0.91 | held |
| 2026-12-18 | CAI | austria | -8.37 | -9.22 | -0.85 | held |
| 2026-12-18 | FCT | italy | +3.36 | +4.16 | +0.80 | held |
| 2026-12-18 | BFG | italy | +3.34 | +4.06 | +0.72 | held |
| 2026-12-18 | SER | uk | -5.93 | -5.49 | +0.44 | held |
| 2026-12-18 | DYVOX | sweden | -6.40 | -6.69 | -0.29 | held |
| 2026-12-18 | XPLRA | norway | +4.48 | +4.30 | -0.18 | held |
| 2026-12-21 | SER | uk | -12.67 | -7.44 | +5.23 | faded |
| 2026-12-21 | KWS | germany | -11.55 | -6.93 | +4.62 | faded |
| 2026-12-21 | XPLRA | norway | -5.67 | -9.45 | -3.78 | extended |
| 2026-12-21 | BGEO | uk | +6.20 | +8.63 | +2.43 | extended |
| 2026-12-21 | MDV | poland | +4.11 | +5.84 | +1.73 | extended |
| 2026-12-21 | HNSA | sweden | -9.68 | -8.09 | +1.59 | faded |
| 2026-12-21 | SZG | germany | +9.72 | +8.13 | -1.59 | faded |
| 2026-12-21 | SSIC | uk | +7.46 | +5.97 | -1.49 | faded |
| 2026-12-21 | AKTR | greece | +5.53 | +6.95 | +1.42 | extended |
| 2026-12-21 | OPM | france | +4.39 | +5.69 | +1.30 | extended |
| 2026-12-21 | DFENS | norway | +5.31 | +6.49 | +1.18 | extended |
| 2026-12-21 | BONEX | sweden | -13.74 | -12.63 | +1.11 | faded |
| 2026-12-21 | LDO | italy | +4.13 | +4.71 | +0.58 | held |
| 2026-12-21 | OPTIMA | greece | -6.49 | -7.01 | -0.52 | held |
| 2026-12-21 | ENO | spain | -13.07 | -12.61 | +0.46 | held |
| 2026-12-21 | MVC | spain | -7.38 | -7.75 | -0.37 | held |
| 2026-12-21 | LOG | spain | -9.46 | -9.21 | +0.25 | held |
| 2026-12-21 | ENG | spain | -7.21 | -7.00 | +0.21 | held |
| 2026-12-21 | FRVIA | france | +5.44 | +5.23 | -0.21 | held |
| 2026-12-21 | MTX | germany | +6.79 | +6.95 | +0.16 | held |
| 2026-12-21 | MLG | poland | +6.02 | +6.02 | +0.00 | held |
| 2026-12-22 | IQMX | finland | -4.40 | +3.92 | +8.32 | reversed |
| 2026-12-22 | HUNT | norway | +3.28 | +7.30 | +4.02 | extended |
| 2026-12-22 | YUBICO | sweden | +5.46 | +7.94 | +2.48 | extended |
| 2026-12-22 | WAS | poland | -7.51 | -5.14 | +2.37 | faded |
| 2026-12-22 | CYNCA | sweden | +5.64 | +7.70 | +2.06 | extended |
| 2026-12-22 | CMP | poland | +4.60 | +3.07 | -1.53 | faded |
| 2026-12-22 | ATS | austria | -5.57 | -6.86 | -1.29 | extended |
| 2026-12-22 | IDEX | norway | -5.47 | -6.57 | -1.10 | extended |
| 2026-12-22 | GENO | norway | +7.11 | +7.85 | +0.74 | held |
| 2026-12-22 | SOI | france | -7.69 | -8.43 | -0.74 | held |
| 2026-12-22 | BKW | switzerland | -10.52 | -11.14 | -0.62 | held |
| 2026-12-22 | BOOZT_DKK | denmark | +8.39 | +9.00 | +0.61 | held |
| 2026-12-22 | PCELL | sweden | +11.08 | +10.55 | -0.53 | held |
| 2026-12-22 | CE | italy | +3.74 | +4.13 | +0.39 | held |
| 2026-12-22 | SIGN | switzerland | +3.93 | +3.60 | -0.33 | held |
| 2026-12-22 | BESI | netherlands | -3.55 | -3.76 | -0.21 | held |
| 2026-12-22 | AIXA | germany | -4.57 | -4.38 | +0.19 | held |
| 2026-12-22 | CENER | belgium | +6.84 | +6.74 | -0.10 | held |
| 2026-12-22 | CGEO | uk | -2.79 | -2.89 | -0.10 | held |
| 2026-12-22 | RKT | uk | -7.65 | -7.72 | -0.07 | held |
| 2026-12-23 | CHG | germany | +4.72 | +7.47 | +2.75 | extended |
| 2026-12-23 | NWG | poland | +3.26 | +5.68 | +2.42 | extended |
| 2026-12-23 | REACH | norway | +4.80 | +7.00 | +2.20 | extended |
| 2026-12-23 | KFAST_B | sweden | +5.60 | +7.26 | +1.66 | extended |
| 2026-12-23 | RF | france | -9.51 | -11.05 | -1.54 | extended |
| 2026-12-23 | EGL | portugal | +3.40 | +4.91 | +1.51 | extended |
| 2026-12-23 | ENO | spain | +3.74 | +4.75 | +1.01 | extended |
| 2026-12-23 | MRB | poland | +5.51 | +6.36 | +0.85 | held |
| 2026-12-23 | BFG | italy | +3.03 | +3.73 | +0.70 | held |
| 2026-12-23 | VISC | sweden | +6.56 | +6.96 | +0.40 | held |
| 2026-12-23 | HUNT | norway | +5.44 | +5.10 | -0.34 | held |
| 2026-12-23 | ENRGY | belgium | -3.81 | -3.60 | +0.21 | held |
| 2026-12-23 | ALO | france | +6.40 | +6.28 | -0.12 | held |
| 2026-12-23 | MOH | greece | -4.39 | -4.30 | +0.09 | held |
| 2026-12-23 | ENDUR | norway | +5.61 | +5.61 | +0.00 | held |
| 2026-12-23 | SOLAR_B | denmark | +3.59 | +3.59 | +0.00 | held |
| 2026-12-24 | ABVX | france | +3.71 | +3.03 | -0.68 | held |
| 2026-12-24 | SOI | france | +3.70 | +3.19 | -0.51 | held |
| 2026-12-24 | RF | france | +2.96 | +3.21 | +0.25 | held |
| 2026-12-24 | AEVS | switzerland | +4.23 | +4.23 | +0.00 | held |
| 2026-12-24 | AKTR | greece | -2.98 | -2.98 | +0.00 | held |
| 2026-12-24 | ATT | poland | +4.45 | +4.45 | +0.00 | held |
| 2026-12-24 | BFG | italy | +3.73 | +3.73 | +0.00 | held |
| 2026-12-24 | BMA | norway | +10.40 | +10.40 | +0.00 | held |
| 2026-12-24 | BTRW | uk | +2.55 | +2.55 | +0.00 | held |
| 2026-12-24 | CHG | germany | +7.47 | +7.47 | +0.00 | held |
| 2026-12-24 | CMCX | uk | +3.29 | +3.29 | +0.00 | held |
| 2026-12-24 | ELPE | greece | -3.49 | -3.49 | +0.00 | held |
| 2026-12-24 | ENDUR | norway | +5.61 | +5.61 | +0.00 | held |
| 2026-12-24 | ENEA | sweden | +10.07 | +10.07 | +0.00 | held |
| 2026-12-24 | ENR | germany | +3.12 | +3.12 | +0.00 | held |
| 2026-12-24 | HUNT | norway | +5.10 | +5.10 | +0.00 | held |
| 2026-12-24 | IMB | uk | +4.87 | +4.87 | +0.00 | held |
| 2026-12-24 | KABE_B | sweden | -12.37 | -12.37 | +0.00 | held |
| 2026-12-24 | KFAST_B | sweden | +7.26 | +7.26 | +0.00 | held |
| 2026-12-24 | MOH | greece | -4.30 | -4.30 | +0.00 | held |
| 2026-12-24 | MRB | poland | +6.36 | +6.36 | +0.00 | held |
| 2026-12-24 | NDX1 | germany | +3.08 | +3.08 | +0.00 | held |
| 2026-12-24 | NWG | poland | +5.68 | +5.68 | +0.00 | held |
| 2026-12-24 | REACH | norway | +7.00 | +7.00 | +0.00 | held |
| 2026-12-24 | RHM | germany | +3.56 | +3.56 | +0.00 | held |
| 2026-12-24 | ROB | poland | +5.04 | +5.04 | +0.00 | held |
| 2026-12-24 | SER | uk | -2.54 | -2.54 | +0.00 | held |
| 2026-12-24 | SOLAR_B | denmark | +3.59 | +3.59 | +0.00 | held |
| 2026-12-24 | VISC | sweden | +6.96 | +6.96 | +0.00 | held |
| 2026-12-28 | BTRW | uk | +2.55 | +2.55 | +0.00 | held |
| 2026-12-28 | CMCX | uk | +3.29 | +3.29 | +0.00 | held |
| 2026-12-28 | IMB | uk | +4.87 | +4.87 | +0.00 | held |
| 2026-12-28 | SER | uk | -2.54 | -2.54 | +0.00 | held |
| 2026-12-29 | NANEXA | sweden | +3.52 | +7.35 | +3.83 | extended |
| 2026-12-29 | ADVE | sweden | +12.76 | +15.84 | +3.08 | extended |
| 2026-12-29 | CHG | germany | +7.80 | +5.50 | -2.30 | faded |
| 2026-12-29 | NGS | norway | +4.56 | +6.86 | +2.30 | extended |
| 2026-12-29 | BEWI | norway | +3.90 | +6.08 | +2.18 | extended |
| 2026-12-29 | ELPE | greece | +3.49 | +5.14 | +1.65 | extended |
| 2026-12-29 | IDEX | norway | -4.76 | -6.35 | -1.59 | extended |
| 2026-12-29 | SENSO | finland | +2.60 | +4.19 | +1.59 | extended |
| 2026-12-29 | TXT | poland | +3.63 | +4.52 | +0.89 | held |
| 2026-12-29 | VU | france | +2.88 | +3.68 | +0.80 | held |
| 2026-12-29 | OVH | france | +4.25 | +4.99 | +0.74 | held |
| 2026-12-29 | HOME | spain | -2.82 | -3.46 | -0.64 | held |
| 2026-12-29 | ART | spain | +2.79 | +3.14 | +0.35 | held |
| 2026-12-29 | GNS | poland | +4.29 | +4.64 | +0.35 | held |
| 2026-12-29 | LINK | norway | +3.69 | +3.69 | +0.00 | held |
| 2026-12-30 | PRS | norway | +6.28 | +8.79 | +2.51 | extended |
| 2026-12-30 | LYKO_A | sweden | +7.25 | +4.94 | -2.31 | faded |
| 2026-12-30 | WAS | poland | +3.24 | +4.86 | +1.62 | extended |
| 2026-12-30 | GREEN | sweden | +7.34 | +8.66 | +1.32 | extended |
| 2026-12-30 | SBLK | greece | +3.44 | +4.35 | +0.91 | held |
| 2026-12-30 | SER | uk | -2.65 | -3.23 | -0.58 | held |
| 2026-12-30 | S92 | germany | -3.81 | -4.16 | -0.35 | held |
| 2026-12-30 | ENEA | sweden | -21.83 | -22.11 | -0.28 | held |
| 2026-12-30 | HUNT | norway | +6.44 | +6.29 | -0.15 | held |
| 2026-12-30 | RS1 | uk | -7.65 | -7.71 | -0.06 | held |
| 2026-12-30 | ORRON | sweden | +6.67 | +6.67 | +0.00 | held |
| 2026-12-31 | AG1 | germany | -2.52 | -2.52 | +0.00 | held |
| 2026-12-31 | AGLX | norway | +6.30 | +6.30 | +0.00 | held |
| 2026-12-31 | ANDF | norway | +6.05 | +6.05 | +0.00 | held |
| 2026-12-31 | ANTO | uk | +6.24 | +6.24 | +0.00 | held |
| 2026-12-31 | BYG | uk | -3.02 | -3.02 | +0.00 | held |
| 2026-12-31 | CALT | italy | +4.53 | +4.53 | +0.00 | held |
| 2026-12-31 | DRW8 | germany | +2.91 | +2.91 | +0.00 | held |
| 2026-12-31 | ENA | poland | -2.72 | -2.72 | +0.00 | held |
| 2026-12-31 | ENEA | sweden | -22.11 | -22.11 | +0.00 | held |
| 2026-12-31 | GREEN | sweden | +8.66 | +8.66 | +0.00 | held |
| 2026-12-31 | HUNT | norway | +6.29 | +6.29 | +0.00 | held |
| 2026-12-31 | IQMX | finland | +2.89 | +2.89 | +0.00 | held |
| 2026-12-31 | JSW | poland | -2.70 | -2.70 | +0.00 | held |
| 2026-12-31 | ORRON | sweden | +6.67 | +6.67 | +0.00 | held |
| 2026-12-31 | PRS | norway | +8.79 | +8.79 | +0.00 | held |
| 2026-12-31 | S92 | germany | -4.16 | -4.16 | +0.00 | held |
| 2026-12-31 | SNT | poland | -2.75 | -2.75 | +0.00 | held |
| 2026-12-31 | SSIC | uk | +5.85 | +5.85 | +0.00 | held |
| 2026-12-31 | UNIBAP | sweden | +5.19 | +5.19 | +0.00 | held |
| 2026-12-31 | WAS | poland | +4.86 | +4.86 | +0.00 | held |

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
| 2026-12-09 | `earnings/2026-12-09-reactions-settled.md` | found | found | 0 |
| 2026-12-10 | `earnings/2026-12-10-reactions-settled.md` | found | found | 0 |
| 2026-12-11 | `earnings/2026-12-11-reactions-settled.md` | found | found | 0 |
| 2026-12-14 | `earnings/2026-12-14-reactions-settled.md` | found | found | 0 |
| 2026-12-15 | `earnings/2026-12-15-reactions-settled.md` | found | found | 0 |
| 2026-12-16 | `earnings/2026-12-16-reactions-settled.md` | found | found | 0 |
| 2026-12-17 | `earnings/2026-12-17-reactions-settled.md` | found | found | 0 |
| 2026-12-18 | `earnings/2026-12-18-reactions-settled.md` | found | found | 0 |
| 2026-12-21 | `earnings/2026-12-21-reactions-settled.md` | found | found | 0 |
| 2026-12-22 | `earnings/2026-12-22-reactions-settled.md` | found | found | 0 |
| 2026-12-23 | `earnings/2026-12-23-reactions-settled.md` | found | found | 0 |
| 2026-12-24 | `earnings/2026-12-24-reactions-settled.md` | found | found | 0 |
| 2026-12-28 | `earnings/2026-12-28-reactions-settled.md` | found | found | 0 |
| 2026-12-29 | `earnings/2026-12-29-reactions-settled.md` | found | found | 0 |
| 2026-12-30 | `earnings/2026-12-30-reactions-settled.md` | found | found | 0 |
| 2026-12-31 | `earnings/2026-12-31-reactions-settled.md` | found | found | 0 |

