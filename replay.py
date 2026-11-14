"""Regenerate values in four source-data sheets of eLife 2025 (PMC12339002) from R's set.seed(1) + rnorm().

Paper: "Hexokinase regulates Mondo-mediated longevity via the PPP and organellar dynamics",
eLife 2025, https://doi.org/10.7554/eLife.89225

The published values are in the CSV transcription next to this script (the sheets Figure 1D and
Figure 1G of elife-89225-fig1-data1.xlsx, Figure S1L of elife-89225-fig1-figsupp1-data3.xlsx and
Figure S3A of elife-89225-fig3-figsupp1-data1.xlsx). The recipe is in blocks.csv: for every block of
cells, the position in the stream of R's rnorm() after set.seed(1) where the block starts, and the
mean (a) and standard deviation (b) of the normal draws:  value = a + b * rnorm_draw.

Needs only NumPy. The Mersenne Twister seeding and the inversion method of R's rnorm are ported
below (R's set.seed scrambling, 32-bit uniforms, two uniforms per normal, Wichura's AS241 qnorm).

Run:  python replay.py     (writes compare.csv; exits non-zero if any claimed cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 1


# --- R's default generator: Mersenne Twister + inversion ----------------------------------------
def r_uniforms(seed, n):
    """First n values of runif() after set.seed(seed) in R (Mersenne-Twister)."""
    s = np.uint32(seed)
    with np.errstate(over="ignore"):
        for _ in range(50):                      # R's initial scrambling of the seed
            s = np.uint32(69069) * s + np.uint32(1)
        seeds = []
        for _ in range(625):                     # dummy[0] = mti, then the 624 state words
            s = np.uint32(69069) * s + np.uint32(1)
            seeds.append(s)
    bg = np.random.MT19937()
    bg.state = {"bit_generator": "MT19937",
                "state": {"key": np.array(seeds[1:], dtype=np.uint32), "pos": 624}}
    u = bg.random_raw(n).astype(np.float64) * 2.3283064365386963e-10
    lo = 0.5 * 2.328306437080797e-10
    u = np.where(u <= 0.0, lo, u)                # R's fixup(): keep the value inside (0, 1)
    return np.where(1.0 - u <= 0.0, 1.0 - lo, u)


def qnorm(p):
    """Wichura's AS241 (PPND16), the algorithm behind R's qnorm()."""
    p = np.asarray(p, dtype=float)
    q = p - 0.5
    out = np.empty_like(p)
    m = np.abs(q) <= 0.425
    r = 0.180625 - q[m] * q[m]
    num = (((((((r * 2509.0809287301226727 + 33430.575583588128105) * r + 67265.770927008700853) * r
               + 45921.953931549871457) * r + 13731.693765509461125) * r + 1971.5909503065514427) * r
            + 133.14166789178437745) * r + 3.387132872796366608)
    den = (((((((r * 5226.495278852545925 + 28729.085735721942674) * r + 39307.89580009271061) * r
               + 21213.794301586595867) * r + 5394.1960214247511077) * r + 687.1870074920579083) * r
            + 42.313330701600911252) * r + 1.0)
    out[m] = q[m] * num / den
    nm = ~m
    pn, qn = p[nm], q[nm]
    r = np.sqrt(-np.log(np.where(qn < 0, pn, 1 - pn)))
    big = r > 5
    v = np.empty_like(r)
    a = r[~big] - 1.6
    v[~big] = ((((((((a * 7.7454501427834140764e-4 + 0.0227238449892691845833) * a + 0.24178072517745061177) * a
                    + 1.27045825245236838258) * a + 3.64784832476320460504) * a + 5.7694972214606914055) * a
                 + 4.6303378461565452959) * a + 1.42343711074968357734)
               / (((((((a * 1.05075007164441684324e-9 + 5.475938084995344946e-4) * a
                       + 0.0151986665636164571966) * a + 0.14810397642748007459) * a
                     + 0.68976733498510000455) * a + 1.6763848301838038494) * a
                   + 2.05319162663775882187) * a + 1.0))
    a = r[big] - 5.0
    v[big] = ((((((((a * 2.01033439929228813265e-7 + 2.71155556874348757815e-5) * a
                    + 0.0012426609473880784386) * a + 0.026532189526576123093) * a
                  + 0.29656057182850489123) * a + 1.7848265399172913358) * a + 5.4637849111641143699) * a
               + 6.6579046435011037772)
              / (((((((a * 2.04426310338993978564e-15 + 1.4215117583164458887e-7) * a
                      + 1.8463183175100546818e-5) * a + 7.868691311456132591e-4) * a
                    + 0.0148753612908506148525) * a + 0.13692988092273580531) * a
                  + 0.59983220655588793769) * a + 1.0))
    out[nm] = np.where(qn < 0, -v, v)
    return out


def r_rnorm(seed, n):
    """First n values of rnorm() after set.seed(seed): two 32-bit uniforms per normal (inversion)."""
    u = r_uniforms(seed, 2 * n)
    big = 134217728.0                             # 2^27
    return qnorm((np.floor(big * u[0::2]) + u[1::2]) / big)


# --- data ----------------------------------------------------------------------------------------
def n_decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


def load_published():
    pub, header = {}, {}
    path = next(HERE.glob("eLife-*.csv"))
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            pub[(r["sheet"], r["column_letter"], int(r["row"]))] = r["value"]
            header[(r["sheet"], r["column_letter"])] = r["column"]
    return pub, header


def main():
    pub, header = load_published()
    blocks = list(csv.DictReader(open(HERE / "blocks.csv", newline="", encoding="utf-8")))
    n_needed = max(int(b["stream_end"]) for b in blocks) + 1
    z = r_rnorm(SEED, n_needed)                   # z[k] = rnorm(n)[k + 1] in R's 1-based indexing

    out, per_block, bad = [], [], []
    for b in blocks:
        sheet, col = b["sheet"], b["column_letter"]
        a, s, dec = float(b["a"]), float(b["b"]), int(b["dec"])
        r0, r1 = int(b["row_first"]), int(b["row_last"])
        st, en = int(b["stream_start"]), int(b["stream_end"])
        draws = a + s * z[st:en + 1]              # generated, unrounded
        if b["kind"] == "direct":
            assert en - st == r1 - r0
            gen, pos = list(draws), list(range(st, en + 1))
        else:                                     # "sorted_trim": keep a band of the draws, sort ascending
            lo, hi = float(b["lo"]), float(b["hi"])
            keep = [(float(g), st + i) for i, g in enumerate(draws) if lo <= round(float(g), dec) <= hi]
            keep.sort()
            assert len(keep) == r1 - r0 + 1, (len(keep), r1 - r0 + 1)
            gen, pos = [g for g, _ in keep], [p for _, p in keep]
        ok = 0
        for k, r in enumerate(range(r0, r1 + 1)):
            text = pub[(sheet, col, r)]
            d = max(dec, n_decimals(text))        # rounded to the digits printed (at least `dec`)
            p, g = float(text), float(gen[k])
            good = abs(p - g) <= 0.5 * 10 ** (-d) + 1e-12
            ok += good
            diff = p - g
            out.append([sheet, header[(sheet, col)], col, r, b["block"], pos[k], text, repr(g),
                        "0" if diff == 0 else f"{diff:.2e}"])
            if not good:
                bad.append((sheet, col, r))
        per_block.append((b["block"], sheet, col, r0, r1, ok, r1 - r0 + 1))

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["sheet", "column", "column_letter", "row", "block", "stream_position",
                    "published", "generated", "diff"])
        w.writerows(out)
    for blk, sheet, col, r0, r1, ok, n in per_block:
        print(f"{blk:7s} {sheet} column {col} rows {r0}-{r1}: {ok} of {n}")
    total = sum(n for *_, n in per_block)
    done = sum(ok for *_, ok, n in per_block)
    print(f"{done} of {total} claimed cells reproduced at the printed precision "
          f"({len(per_block)} blocks, R set.seed({SEED}) + rnorm)")
    if bad:
        print("NOT reproduced:", bad)
        sys.exit(1)


if __name__ == "__main__":
    main()
