"""Consistency checks that need no more than the transcribed sheets, blocks.csv and the seed-1 stream.

Run:  python checks.py
Every number quoted in README.md's "Supporting observations" and "Not explained" comes from here.
"""
import csv
from pathlib import Path

import numpy as np

import replay

HERE = Path(__file__).resolve().parent
pub, header = replay.load_published()
blocks = list(csv.DictReader(open(HERE / "blocks.csv", newline="", encoding="utf-8")))
Z = replay.r_rnorm(replay.SEED, max(int(b["stream_end"]) for b in blocks) + 1)
SHEETS = ["Figure 1D", "Figure 1G", "Figure S1L", "Figure S3A"]
FILES = {"Figure 1D": "fig1-data1", "Figure 1G": "fig1-data1", "Figure S1L": "fig1-figsupp1-data3",
         "Figure S3A": "fig3-figsupp1-data1"}


def columns(sheet):
    return sorted({c for (s, c, _) in pub if s == sheet})


def rows_of(sheet, col):
    return sorted(r for (s, c, r) in pub if s == sheet and c == col)


def claimed(sheet, col):
    out = {}
    for b in blocks:
        if b["sheet"] == sheet and b["column_letter"] == col:
            for k, r in enumerate(range(int(b["row_first"]), int(b["row_last"]) + 1)):
                out[r] = b
    return out


def ranges(rs):
    rs, out = sorted(rs), []
    for r in rs:
        if out and r == out[-1][1] + 1:
            out[-1][1] = r
        else:
            out.append([r, r])
    return ",".join(f"{a}" if a == b else f"{a}-{b}" for a, b in out) or "-"


print("1. Cells per column: transcribed, reproduced by blocks.csv, not reproduced")
tot_all = tot_cl = 0
for sheet in SHEETS:
    for col in columns(sheet):
        rs = rows_of(sheet, col)
        cl = claimed(sheet, col)
        miss = [r for r in rs if r not in cl]
        tot_all += len(rs); tot_cl += len(cl)
        print(f"   {sheet} {col} ({header[(sheet, col)]}): {len(rs)} cells, {len(cl)} reproduced, "
              f"not reproduced rows {ranges(miss)}")
print(f"   total: {tot_all} cells, {tot_cl} reproduced, {tot_all - tot_cl} not reproduced")

print("\n2. Sample mean and SD of the reproduced cells vs the generating mean (a) and SD (b)")
for sheet in SHEETS:
    for col in columns(sheet):
        cl = claimed(sheet, col)
        if not cl:
            continue
        v = np.array([float(pub[(sheet, col, r)]) for r in sorted(cl)])
        bl = next(iter(cl.values()))
        a = float(bl["a"]); s = float(bl["b"])
        print(f"   {sheet} {col}: n={len(v):2d} mean={v.mean():.3f} sd={v.std(ddof=1):.3f}   a={a} b={s}")

print("\n3. Figure 1D column E ('glp-1; hxk-1i') is stored with up to 7 decimals; the other columns have 2 or 3")
for sheet in SHEETS:
    for col in columns(sheet):
        nd = [replay.n_decimals(pub[(sheet, col, r)]) for r in rows_of(sheet, col)]
        print(f"   {sheet} {col}: max decimals printed {max(nd)}; cells with >3 decimals {sum(d > 3 for d in nd)}")
d = [abs(float(pub[("Figure 1D", "E", r)]) - (1.25 + 0.33 * Z[4527 + r - 3])) for r in range(3, 48)]
print(f"   Figure 1D column E: largest |published - (1.25 + 0.33 z)| over 45 cells = {max(d):.2e} "
      f"(half of the 7th decimal = 5.00e-08)")

print("\n4. Rows 3-5 of the Figure S1L and Figure S3A columns are not on the stream block; compare their mean "
      "with the block's mean parameter a")
for sheet, cols in (("Figure S1L", "ABCDEF"), ("Figure S3A", "ABCDEF")):
    for col in cols:
        first3 = [float(pub[(sheet, col, r)]) for r in (3, 4, 5)]
        bl = [b for b in blocks if b["sheet"] == sheet and b["column_letter"] == col]
        a = float(bl[0]["a"])
        print(f"   {sheet} {col}: rows 3-5 = {first3}, mean {np.mean(first3):.4f}; a = {a}; "
              f"difference {np.mean(first3) - a:+.4f}")

print("\n5. Figure S1L column E ('daf-2; hxk-1i'): rows 6-43 are ascending; they equal the draws 3979-4027 "
      "(49 draws, a=2.25, b=0.97) that fall in [0.92, 3.30], sorted")
vals = [float(pub[("Figure S1L", "E", r)]) for r in range(6, 44)]
print(f"   rows 6-43 ascending: {all(x <= y for x, y in zip(vals, vals[1:]))}; min {min(vals)}, max {max(vals)}")
g = 2.25 + 0.97 * Z[3979:4028]
inside = [round(float(x), 2) for x in g if 0.92 <= round(x, 2) <= 3.30]
outside = sorted(round(float(x), 2) for x in g if not 0.92 <= round(x, 2) <= 3.30)
print(f"   draws in band: {len(inside)}; outside: {len(outside)} -> {outside}")
print(f"   sorted in-band draws equal the 38 published values: {sorted(inside) == vals}")
print(f"   the 11 draws left out are all below {min(vals)} or above {max(vals)}: "
      f"{all(x < min(vals) or x > max(vals) for x in outside)}")
print(f"   (the published rows 3-5 of this column are {[pub[('Figure S1L', 'E', r)] for r in (3, 4, 5)]}, "
      f"mean {np.mean([float(pub[('Figure S1L', 'E', r)]) for r in (3, 4, 5)]):.2f})")
print("   how many columns of the other three sheets are ascending from row 6 on: "
      + str(sum(all(float(pub[(s, c, r)]) <= float(pub[(s, c, r + 1)]) for r in rows_of(s, c)[3:-1])
                for s in SHEETS for c in columns(s) if (s, c) != ("Figure S1L", "E") and s in ("Figure S1L", "Figure S3A"))))

print("\n6. Cells inside a column's reproduced span that the block recipe does not reproduce "
      "(published value, and the draw expected on the column's main stream diagonal)")
for sheet in ("Figure S1L", "Figure S3A"):
    for col in columns(sheet):
        cl = claimed(sheet, col)
        if not cl or (sheet, col) == ("Figure S1L", "E"):
            continue
        main = max({b["block"]: b for b in cl.values()}.values(), key=lambda b: int(b["row_last"]) - int(b["row_first"]))
        a, s = float(main["a"]), float(main["b"])
        diag = int(main["stream_start"]) - int(main["row_first"])
        lo, hi = min(cl), max(cl)
        items = []
        for r in rows_of(sheet, col):
            if lo <= r <= hi and r not in cl:
                gdraw = a + s * Z[diag + r]
                tag = " [equal at printed precision, but in a run shorter than 3]" if abs(gdraw - float(pub[(sheet, col, r)])) <= 0.5 * 10 ** -max(2, replay.n_decimals(pub[(sheet, col, r)])) + 1e-12 else ""
                items.append(f"row {r}: {pub[(sheet, col, r)]} (draw {diag + r}: {gdraw:.3f}){tag}")
        print(f"   {sheet} {col} rows {lo}-{hi}: {len(items)} cells not reproduced" + ("; " + "; ".join(items[:14]) if items else ""))
        if len(items) > 14:
            print(f"      ... {len(items) - 14} more")

print("\n6b. Figure S1L column D row 6: published 0.08; draw 3930 (a=2.35, b=0.86) gives "
      f"{2.35 + 0.86 * Z[3930]:.3f}")

print("\n7. Stream layout: reproduced blocks in stream order (positions are 0-based draws of rnorm after set.seed(1))")
order = sorted(blocks, key=lambda b: int(b["stream_start"]))
prev = None
for b in order:
    st, en = int(b["stream_start"]), int(b["stream_end"])
    gap = "" if prev is None else (f"  [gap of {st - prev - 1} draws]" if st - prev - 1 > 0 else "")
    print(f"   {st:5d}-{en:5d}  {b['block']:7s}{gap}")
    prev = max(prev or 0, en)

print("\n8. Rows per column vs the paper's legends: Figure 1D and 1G legends say N=3 biological replicates; "
      "each column has 45 rows")
for sheet in ("Figure 1D", "Figure 1G"):
    print("   " + sheet + ": " + ", ".join(f"{c}={len(rows_of(sheet, c))}" for c in columns(sheet)))

print("\n9. Duplicate values on one stream position: Figure S3A column F rows 43 and 44")
print(f"   rows 43, 44 = {pub[('Figure S3A', 'F', 43)]}, {pub[('Figure S3A', 'F', 44)]}; "
      f"the draw at position 3267 (a=1.615, b=0.45) is {1.615 + 0.45 * Z[3267]:.4f}")

print("\n10. NumPy port of R's rnorm vs R itself (needs Rscript; skipped otherwise)")
import shutil
import subprocess
import tempfile

if shutil.which("Rscript"):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["Rscript", "-e", f"set.seed({replay.SEED}); writeBin(rnorm(5000), '{td}/r.bin')"], check=True)
        r = np.fromfile(f"{td}/r.bin")
    mine = replay.r_rnorm(replay.SEED, 5000)
    diff = np.abs(r - mine)
    print(f"   5000 draws: {int((diff > 0).sum())} differ, largest difference {diff.max():.1e}")
else:
    print("   Rscript not found")
