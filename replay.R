# Regenerate values in four source-data sheets of eLife 2025 (PMC12339002) from set.seed(1) + rnorm().
# Paper: "Hexokinase regulates Mondo-mediated longevity via the PPP and organellar dynamics",
# https://doi.org/10.7554/eLife.89225
# Same recipe as replay.py, in base R: blocks.csv gives, for every block of cells, where it starts in the
# stream of rnorm() after set.seed(1) and the mean (a) and sd (b); value = a + b * rnorm draw.
# Run:  Rscript replay.R     (exits non-zero if any claimed cell fails to reproduce)

pubfile <- list.files(pattern = "^eLife-.*\\.csv$")[1]
pub <- read.csv(pubfile, colClasses = "character", encoding = "UTF-8")
blocks <- read.csv("blocks.csv", colClasses = "character")
key <- paste(pub$sheet, pub$column_letter, pub$row, sep = "|")
ndec <- function(s) ifelse(grepl(".", s, fixed = TRUE), nchar(sub("^[^.]*\\.", "", s)), 0L)

set.seed(1)
n_needed <- max(as.integer(blocks$stream_end)) + 1
z <- rnorm(n_needed)          # z[k + 1] is the stream position k used in blocks.csv (0-based)

total <- 0L; done <- 0L
for (i in seq_len(nrow(blocks))) {
  b <- blocks[i, ]
  a <- as.numeric(b$a); s <- as.numeric(b$b); dec <- as.integer(b$dec)
  r0 <- as.integer(b$row_first); r1 <- as.integer(b$row_last)
  st <- as.integer(b$stream_start); en <- as.integer(b$stream_end)
  draws <- a + s * z[(st + 1):(en + 1)]
  if (b$kind == "direct") {
    gen <- draws
  } else {                     # sorted_trim: keep a band of the draws, sort ascending
    keep <- round(draws, dec) >= as.numeric(b$lo) & round(draws, dec) <= as.numeric(b$hi)
    gen <- sort(draws[keep])
  }
  stopifnot(length(gen) == r1 - r0 + 1)
  text <- pub$value[match(paste(b$sheet, b$column_letter, r0:r1, sep = "|"), key)]
  d <- pmax(dec, ndec(text))
  ok <- abs(as.numeric(text) - gen) <= 0.5 * 10^(-d) + 1e-12
  cat(sprintf("%-7s %s column %s rows %d-%d: %d of %d\n", b$block, b$sheet, b$column_letter, r0, r1, sum(ok), length(ok)))
  total <- total + length(ok); done <- done + sum(ok)
}
cat(sprintf("%d of %d claimed cells reproduced at the printed precision (%d blocks, R set.seed(1) + rnorm)\n",
            done, total, nrow(blocks)))
if (done != total) quit(status = 1)
