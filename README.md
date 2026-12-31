# Reproducing data in "Hexokinase regulates Mondo-mediated longevity via the PPP and organellar dynamics" with a random number generator

**Summary**
- 1,063 of the 1,158 numeric cells in four source-data sheets (Figure 1D, Figure 1G, Figure S1L, Figure S3A: "MML-1 nuclear localization" per worm group) are equal to output of R's `set.seed(1)` followed by `rnorm()`: each column (or piece of a column) is `mean + sd * draw`, rounded to two decimals as printed.
- All of Figure 1D and Figure 1G (540 cells) reproduce. Figure S1L, 1G and 1D are consecutive slices of one stream (positions 3769-4616, 0-based), in sheet-column order; Figure S3A lies earlier in it.
- The paper presents the sheets as "Raw data" of the figures and says nothing about simulated or generated values.
- Strongest supporting observation: Figure 1D column "glp-1; hxk-1i" is stored with 7 decimals, and each of its 45 cells is within 4.94e-08 of the unrounded draw `1.25 + 0.33 * z`.
- 95 cells do not reproduce (listed under "Not explained"), among them rows 3-5 of most Figure S1L and Figure S3A columns.

## Paper

Laboy R, Ndoci M, Syed ST, Vonolfen M, Ballhysa E, Droth T, Schilling K, Loehrke A, Atanassov I, Antebi A. "Hexokinase regulates Mondo-mediated longevity via the PPP and organellar dynamics". *eLife* 2025, 12:RP89225.
DOI: <https://doi.org/10.7554/eLife.89225> - Europe PMC: <https://europepmc.org/article/PMC/PMC12339002>

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The values are in the figure source-data spreadsheets (open access, PMC12339002): `elife-89225-fig1-data1.xlsx` (sheets Figure 1D and Figure 1G), `elife-89225-fig1-figsupp1-data3.xlsx` (Figure S1L) and `elife-89225-fig3-figsupp1-data1.xlsx` (Figure S3A). Each column is one *C. elegans* group (for example "N2; luci", "glp-1; hxk-1i"); the values are MML-1::GFP nuclear localization. The repository's CSV transcribes the four sheets (1,158 numeric cells; non-breaking spaces in headers replaced by spaces).

What the paper says:
- Supplementary material: "Raw data from Figure 1." and "Raw data from Figure 1—figure supplement 1." and "Raw data from Figure 3—figure supplement 1."
- Data availability: "All data generated is included in the manuscript, including file sources of raw data."
- Figure 1 legend (G): "Quantification of MML-1 nuclear localization in wild-type and isp-1(qm150) mutants upon luci, hxk-1i, and hxk-2i in day 1 adult worms (N=3)". Figure 1D: "MML-1::GFP was quantified in nuclei from intestinal cells (white arrows) in day 1 adult worms (N=3)."
- Statistical analysis and software: "The number of biological replicates is shown in the figure legends as ‘N’, while the number of worms is presented as ‘n’." and "Image analysis was performed using the open-source Fiji package software."
- The only randomness mentioned (Statistical analysis and software): "For co-localization analysis, Costes’ randomization was performed to determine statistical significance." It does not describe these values.

## Finding

The blocks are consecutive `rnorm(n, mean, sd)` calls of one R session (R's default Mersenne-Twister and inversion):

```r
# eLife 2025 (PMC12339002), source-data sheets Figure 1D, 1G, S1L, S3A: R set.seed(1), then consecutive rnorm() calls.
# Each line draws one block of cells as round(rnorm(n, mean, sd), digits); unused draws are consumed and dropped.
set.seed(1)
invisible(rnorm(2864))   # unused draws 0-2863
s3a_a1 <- round(rnorm(45, 2.475, 0.68), 2)  # Figure S3A column A rows 6-50
invisible(rnorm(1))   # unused draw 2909
s3a_a2 <- round(rnorm(3, 2.475, 0.68), 2)  # Figure S3A column A rows 52-54
invisible(rnorm(58))   # unused draws 2913-2970
s3a_b1 <- round(rnorm(7, 0.653, 0.32), 2)  # Figure S3A column B rows 3-9
invisible(rnorm(1))   # unused draw 2978
s3a_b2 <- round(rnorm(3, 0.653, 0.32), 2)  # Figure S3A column B rows 11-13
invisible(rnorm(4))   # unused draws 2982-2985
s3a_b3 <- round(rnorm(6, 0.653, 0.32), 2)  # Figure S3A column B rows 18-23
invisible(rnorm(1))   # unused draw 2992
s3a_b4 <- round(rnorm(5, 0.653, 0.32), 2)  # Figure S3A column B rows 25-29
invisible(rnorm(1))   # unused draw 2998
s3a_b5 <- round(rnorm(4, 0.653, 0.32), 2)  # Figure S3A column B rows 31-34
invisible(rnorm(31))   # unused draws 3003-3033
s3a_c1 <- round(rnorm(17, 4.665, 0.72), 2)  # Figure S3A column C rows 10-26
invisible(rnorm(1))   # unused draw 3051
s3a_c2 <- round(rnorm(20, 4.665, 0.72), 2)  # Figure S3A column C rows 28-47
invisible(rnorm(57))   # unused draws 3072-3128
s3a_e1 <- round(rnorm(10, 1.215, 0.42), 2)  # Figure S3A column E rows 6-15
invisible(rnorm(14))   # unused draws 3139-3152
s3a_e2 <- round(rnorm(7, 1.215, 0.42), 2)  # Figure S3A column E rows 21-27
invisible(rnorm(19))   # unused draws 3160-3178
s3a_d <- round(rnorm(50, 4.935, 0.73), 2)  # Figure S3A column D rows 6-55
s3a_f1 <- round(rnorm(5, 1.615, 0.45), 2)  # Figure S3A column F rows 6-10
invisible(rnorm(2))   # unused draws 3234-3235
s3a_f2 <- round(rnorm(17, 1.615, 0.45), 2)  # Figure S3A column F rows 12-28
invisible(rnorm(1))   # unused draw 3253
s3a_f3 <- round(rnorm(14, 1.615, 0.45), 2)  # Figure S3A column F rows 30-43
s3a_f4 <- round(rnorm(9, 1.615, 0.45), 2)  # Figure S3A column F rows 45-53
invisible(rnorm(1))   # unused draw 3277
s3a_f5 <- round(rnorm(5, 1.615, 0.45), 2)  # Figure S3A column F rows 55-59
invisible(rnorm(486))   # unused draws 3283-3768
s1l_a <- round(rnorm(57, 2.13, 0.87), 2)  # Figure S1L column A rows 6-62
s1l_b <- round(rnorm(52, 1.04, 0.53), 2)  # Figure S1L column B rows 6-57
s1l_c <- round(rnorm(52, 0.987, 0.23), 2)  # Figure S1L column C rows 6-57
invisible(rnorm(1))   # unused draw 3930
s1l_d <- round(rnorm(48, 2.35, 0.86), 2)  # Figure S1L column D rows 7-54
s1l_e_all <- round(rnorm(49, 2.25, 0.97), 2)  # Figure S1L column E: 49 draws, then keep 0.92-3.30, sorted
s1l_e <- sort(s1l_e_all[s1l_e_all >= 0.92 & s1l_e_all <= 3.30])  # rows 6-43
s1l_f <- round(rnorm(49, 2.32, 0.41), 2)  # Figure S1L column F rows 6-54
f1g_a <- round(rnorm(45, 2.2, 0.45), 2)  # Figure 1G column A rows 3-47
f1g_b <- round(rnorm(45, 1.0, 0.23), 2)  # Figure 1G column B rows 3-47
f1g_c <- round(rnorm(45, 1.09, 0.32), 2)  # Figure 1G column C rows 3-47
f1g_d <- round(rnorm(45, 3.5, 0.56), 2)  # Figure 1G column D rows 3-47
f1g_e <- round(rnorm(45, 1.23, 0.24), 2)  # Figure 1G column E rows 3-47
f1g_f <- round(rnorm(45, 1.13, 0.34), 2)  # Figure 1G column F rows 3-47
f1d_a <- round(rnorm(45, 2.02, 0.48), 2)  # Figure 1D column A rows 3-47
f1d_b <- round(rnorm(45, 1.1, 0.26), 2)  # Figure 1D column B rows 3-47
f1d_c <- round(rnorm(45, 0.94, 0.3), 2)  # Figure 1D column C rows 3-47
f1d_d <- round(rnorm(45, 3.87, 0.71), 2)  # Figure 1D column D rows 3-47
f1d_e <- round(rnorm(45, 1.25, 0.33), 7)  # Figure 1D column E rows 3-47
f1d_f <- round(rnorm(45, 0.89, 0.39), 2)  # Figure 1D column F rows 3-47
```

- **Distributions.** Each column has its own mean and SD (the paper states none): the roundest values, found by fitting, that reproduce every claimed cell. Draws are not clipped.
- **Stream positions.** Figure S1L, 1G and 1D are contiguous (3769-4616) except draw 3930 and the 11 draws dropped from column E. Figure S3A sits at 2864-3282, with gaps; 486 draws (3283-3768) lie between it and Figure S1L.
- **Derived columns.** None found; every cell is a single value.
- **Rows 3-5.** In Figure S1L and most of Figure S3A the first three rows of a column are not on the stream; blocks mostly start at row 6.
- The paper does not say these values were simulated or generated.

Run `python replay.py` (NumPy only; writes `compare.csv`) or `Rscript replay.R`. Both end with:

`1063 of 1063 claimed cells reproduced at the printed precision (35 blocks, R set.seed(1) + rnorm)`

## Published vs generated values

Figure 1D (all 45 rows per column reproduce; rows 3, 4, 46, 47 shown; generated values are rounded to the printed digits):

<table>
<tr><th rowspan="2">row</th><th colspan="2">N2; luci</th><th colspan="2">N2; hxk-1i</th><th colspan="2">N2; hxk-2i</th><th colspan="2">glp-1; luci</th><th colspan="2">glp-1; hxk-1i</th><th colspan="2">glp-1; hxk-2i</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>1.89</td><td>1.89</td><td>1.46</td><td>1.46</td><td>1.33</td><td>1.33</td><td>4.22</td><td>4.22</td><td>1.3374201</td><td>1.3374201</td><td>0.89</td><td>0.89</td></tr>
<tr><td>4</td><td>1.68</td><td>1.68</td><td>1.38</td><td>1.38</td><td>0.82</td><td>0.82</td><td>3.59</td><td>3.59</td><td>0.7487163</td><td>0.7487163</td><td>1.45</td><td>1.45</td></tr>
<tr><td>46</td><td>2.45</td><td>2.45</td><td>1.13</td><td>1.13</td><td>1.2</td><td>1.20</td><td>2.3</td><td>2.30</td><td>0.9524562</td><td>0.9524562</td><td>0.56</td><td>0.56</td></tr>
<tr><td>47</td><td>1.9</td><td>1.90</td><td>1.17</td><td>1.17</td><td>1.22</td><td>1.22</td><td>5.81</td><td>5.81</td><td>1.4511751</td><td>1.4511751</td><td>1.02</td><td>1.02</td></tr>
</table>

Selected cells from the other blocks (first and last cell of a block; `compare.csv` has every cell with the unrounded generated value and the difference):

| sheet | column | row | stream position | published | generated |
|---|---|---|---|---|---|
| Figure 1G | A: N2; luci | 3 | 4077 | 1.53 | 1.53 |
| Figure 1G | A: N2; luci | 47 | 4121 | 1.69 | 1.69 |
| Figure S1L | A: N2; luci | 6 | 3769 | 1.29 | 1.29 |
| Figure S1L | A: N2; luci | 62 | 3825 | 3.25 | 3.25 |
| Figure S1L | E: daf-2; hxk-1i | 6 | 4003 | 0.94 | 0.94 |
| Figure S1L | E: daf-2; hxk-1i | 43 | 3994 | 3.22 | 3.22 |
| Figure S3A | A: luci | 6 | 2864 | 3.1 | 3.10 |
| Figure S3A | C: T25B9.9i luci | 10 | 3034 | 4.57 | 4.57 |
| Figure S3A | D: tkt-1i luci | 6 | 3179 | 5.65 | 5.65 |
| Figure S3A | D: tkt-1i luci | 55 | 3228 | 5.25 | 5.25 |

## Supporting observations (`python checks.py`)

1. **Seven-decimal column.** Figure 1D "glp-1; hxk-1i" has up to 7 decimals in all 45 cells; every other column in the four sheets has 2 or 3. The largest |published - (1.25 + 0.33 z)| is 4.94e-08 (check 3).
2. **Sorted, trimmed column.** Figure S1L "daf-2; hxk-1i" rows 6-43 are in ascending order (0.94 to 3.22). They equal the 38 of the 49 draws 3979-4027 (`2.25 + 0.97 z`) that fall in 0.92-3.30; the 11 left out (-0.08, 0.28, 0.45, 0.48, 0.88, 0.91, 3.52, 3.58, 3.81, 3.87, 4.04) are all below 0.94 or above 3.22. No other column of Figure S1L or Figure S3A is sorted. The cut-offs are only bounded: 0.91-0.94 and 3.22-3.52 (check 5).
3. **Mean of rows 3-5.** In the six Figure S1L columns, the mean of rows 3-5 is within 0.007 of the block's mean parameter (for example 2.2500 against 2.25 in column E, 2.1333 against 2.13 in column A). In Figure S3A it is within 0.011 for columns C, D and F and further away for A, B and E (check 4).
4. **Repeated value.** Figure S3A "hxk-1i tkt-1i" rows 43 and 44 both read 1.58 and both fit the same draw position (3267) (check 9).
5. **Port check.** `replay.py`'s NumPy generator differs from R's `rnorm` in 174 of 5000 draws, by at most 2.2e-16 (check 10); `replay.R` uses R itself.

## Not explained

- **Figure S1L: 19 of 315 cells.** Rows 3-5 of all six columns (18 cells) and row 6 of "daf-2; luci" (0.08; the draw at 3930 would give 2.078).
- **Figure S3A: 76 of 303 cells.** Column A: rows 3-5 and row 51 (3.11 against a draw of 3.104). B "hxk-1i luci": 23 of 48 (rows 10, 14-17, 24, 30, 35-50). C "T25B9.9i luci": 14 of 51 (rows 3-9, 27, 48-53; row 27 reads 6.73 where the draw gives 6.370). D: rows 3-5. E "hxk-1i T25B9.9i": 25 of 42. F "hxk-1i tkt-1i": 7 of 57. In B, C, E and F the reproduced cells form runs separated by non-matching cells and by shifts along the stream (E rows 21-27 sit 9 draws further than rows 6-15). Possible explanations: values edited after generation, or several calls per column; not determined. Cells matching in runs shorter than 3 (B row 16, E rows 17-18) are not claimed.
- **Stream gaps.** 3283-3768, the gaps inside Figure S3A (check 7) and draw 3930; what consumed them is unknown.
- **Parameters.** The Figure S3A means (2.475, 0.653, 4.665, 4.935, 1.215, 1.615) are not round to two decimals, unlike most others.
- **Origin.** How the values entered the sheets is not determined by anything in the files.
- No other sheet of the three workbooks, and none of the seven other source-data workbooks of the paper (`screen/other_source_data/`, `rngdetect screen --deep`: no hits), reproduces from this stream.

## Open checks

- Compare with earlier versions (the reviewed preprint, a bioRxiv preprint) and their source data: not searched.
- Whether the plotted points of the four figures are these cells: not checked against the PDF.
- Supplementary file 1B and the original image measurements were not available. No summary statistic of these cells is printed in the legends, so none was recomputed.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- R's `rnorm` uses inversion: two 32-bit Mersenne-Twister uniforms per normal, after R's seed scrambling. Position `k` is `rnorm(...)[k + 1]`; the alignment is even (no earlier odd number of `runif` draws). In `rngdetect` terms the stream is `r_mt:normal:even`, seed 1.
- The generated "Generator details" kit section below covers the 846 cells of the screen's own fits, one call per block. `blocks.csv` goes further: it adds Figure 1D "glp-1; luci" row 47, the sorted column, Figure S3A pieces, and uses round parameters for Figure S3A "luci" (2.475, 0.68: 48 of 52 cells) where the kit uses unrounded ones (2.4759908822283463, 0.6797053453933973) that still miss 3 cells.
- A cell is reproduced when |published - generated| is at most half a unit of the last printed digit (at least two decimals). `generated` in `compare.csv` is the unrounded `a + b * z`.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'Figure 1D. MML-1 nuclear localization under hexokinase knock' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4392, 2.02, 0.48)` | 4347–4391 | 45 of 45 |
| F1B2 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'N2; hxk-1i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4437, 1.1, 0.26)` | 4392–4436 | 45 of 45 |
| F1B3 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'N2; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4482, 0.94, 0.3)` | 4437–4481 | 45 of 45 |
| F1B4 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'glp-1; hxk-1i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4572, 1.25, 0.33)` | 4527–4571 | 45 of 45 |
| F1B5 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'glp-1; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4617, 0.89, 0.39)` | 4572–4616 | 45 of 45 |
| F1B6 | elife-89225-fig1-data1.xlsx [Figure 1D], column 'glp-1; luci' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4526, 3.87, 0.71)` | 4482–4525 | 44 of 44 |
| F2B1 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'Figure 1G. MML-1 nuclear localization under hexokinase knock' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4122, 2.2, 0.45)` | 4077–4121 | 45 of 45 |
| F2B2 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'N2; hxk-1i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4167, 1, 0.23)` | 4122–4166 | 45 of 45 |
| F2B3 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'N2; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4212, 1.09, 0.32)` | 4167–4211 | 45 of 45 |
| F2B4 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'isp-1; luci' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4257, 3.5, 0.56)` | 4212–4256 | 45 of 45 |
| F2B5 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'isp-1; hxk-1i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4302, 1.23, 0.24)` | 4257–4301 | 45 of 45 |
| F2B6 | elife-89225-fig1-data1.xlsx [Figure 1G], column 'isp-1; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4347, 1.13, 0.34)` | 4302–4346 | 45 of 45 |
| F3B1 | elife-89225-fig1-figsupp1-data3.xlsx [Figure S1L], column 'Figure 1 - figure supplement 1L. MML-1::GFP nuclear | — (R's generator) | R: `set.seed(1)`, then `rnorm(3826, 2.13, 0.87)` | 3769–3825 | 57 of 57 |
| F3B2 | elife-89225-fig1-figsupp1-data3.xlsx [Figure S1L], column 'N2; hxk-1i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(3878, 1.04, 0.53)` | 3826–3877 | 52 of 52 |
| F3B3 | elife-89225-fig1-figsupp1-data3.xlsx [Figure S1L], column 'N2; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(3930, 0.987, 0.23)` | 3878–3929 | 52 of 52 |
| F3B4 | elife-89225-fig1-figsupp1-data3.xlsx [Figure S1L], column 'daf-2; hxk-2i' | — (R's generator) | R: `set.seed(1)`, then `rnorm(4077, 2.32, 0.41)` | 4028–4076 | 49 of 49 |
| F3B5 | elife-89225-fig1-figsupp1-data3.xlsx [Figure S1L], column 'daf-2; luci' | — (R's generator) | R: `set.seed(1)`, then `rnorm(3979, 2.35, 0.86)` | 3931–3978 | 48 of 48 |
| F4B1 | elife-89225-fig3-figsupp1-data1.xlsx [Figure S3A], column 'Figure 3-figure supplement 1A. MML-1::GFP nuclear l | — (R's generator) | R: `set.seed(1)`, then `rnorm(2913, 2.4759908822283463, 0.6797053453933973)` | 2864–2912 | 46 of 49 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `eLife-2025-PMC12339002-10.7554--elife.89225-mml-1-nuclear-localization.csv` | the four sheets, transcribed (file, sheet, column, row, value) |
| `blocks.csv` | the recipe: one row per block of cells |
| `replay.py` | NumPy-only replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.R` | the same recipe in base R |
| `checks.py` | consistency checks (numbered as in "Supporting observations") |
| `compare.csv` | published, generated and difference for every claimed cell |
| `screen/` | saved `rngdetect screen` output for the seven other source-data workbooks |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Funding table; Funding; Acknowledgements). "Max Planck Society to Shamsh Tabrez Syed, Maximilian Vonolfen, Anna Loehrke, Tim Droth, Ilian Atanassov, Adam Antebi. Cologne Graduate School of Ageing Research to Raymond Laboy, Eugen Ballhysa, Klara Schilling. EU Erasmus Fellowship to Marjana Ndoci." "Open access funding provided by Max Planck Society." "This work was funded by the Max Planck Society and the Cologne Graduate School of Ageing Research (CGA)."
