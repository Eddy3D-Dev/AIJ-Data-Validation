# Served as cases/D/source/ by scripts/build_api.py. Verbatim from Eddy3D testing/aij/extract_caseD.py (the extraction
# Eddy3D's Case D fixtures were scored with); keep the two in step.
"""Convert case-d/LF_caseD.xls (cell-identical to Zenodo's LF_caseD.xls) into AIJ-UWE-style CSVs for the Eddy3D validation harness.

Writes, next to each other under <validation root>/reference/aij_D/:
  AF_caseD.csv    approach flow: z (m), U (m/s), k (m2/s2)            -- model scale
  RS_caseD_T.csv  thermistor scalar velocity, 78 pts x 3 directions   -- x,y,z in mm
  RS_caseD_S.csv  split-fibre probe, 33 pts, full components, 0 deg   -- x,y,z in mm
Unmeasured values are written as the benchmark's -999.9 sentinel, which ReferenceTable reads as NaN.
"""
import sys, xlrd
SRC = sys.argv[1] if len(sys.argv) > 1 else "C:/Eddy3DRel/aij/case-d/LF_caseD.xls"
OUT = sys.argv[2] if len(sys.argv) > 2 else "C:/Eddy3DVal/reference/aij_D"
MISSING = -999.9
bk = xlrd.open_workbook(SRC)

def num(v):
    return float(v) if isinstance(v, float) else MISSING

# ---- approach flow -------------------------------------------------------------------------
I = bk.sheet_by_name('Inflow')
rows = []
for r in range(3, I.nrows):
    v = I.row_values(r)
    if isinstance(v[1], float):
        rows.append((v[1] / 1000.0, v[3], v[5]))        # z mm -> m
with open(f"{OUT}/AF_caseD.csv", "w", newline="") as f:
    f.write("z (m),U (m/s),k (m2/s2)\n")
    for z, u, k in rows:
        f.write(f"{z:.6g},{u:.6g},{k:.6g}\n")
print(f"AF_caseD.csv: {len(rows)} profile points, z = {rows[0][0]} .. {rows[-1][0]} m")

# ---- thermistor, three directions ---------------------------------------------------------
T = bk.sheet_by_name('Results (Exp_T)')
tr = [v for v in (T.row_values(r) for r in range(5, T.nrows)) if isinstance(v[0], float)]
with open(f"{OUT}/RS_caseD_T.csv", "w", newline="") as f:
    f.write("No.,x[mm],y[mm],z[mm],Vs_000 (m/s),Vs_225 (m/s),Vs_450 (m/s)\n")
    for v in tr:
        f.write(f"{int(v[0])},{v[1]:g},{v[2]:g},{v[3]:g},{num(v[4]):g},{num(v[5]):g},{num(v[6]):g}\n")
meas = sum(1 for v in tr if isinstance(v[4], float))
print(f"RS_caseD_T.csv: {len(tr)} points, {meas} measured at 0 deg, "
      f"{sum(1 for v in tr if all(isinstance(v[c],float) for c in (4,5,6)))} at all three")

# ---- split fibre probe, 0 deg only --------------------------------------------------------
S = bk.sheet_by_name('Results (Exp_S)')
sr = [v for v in (S.row_values(r) for r in range(3, S.nrows))
      if isinstance(v[0], float) and len(v) > 12 and isinstance(v[4], float)]
with open(f"{OUT}/RS_caseD_S.csv", "w", newline="") as f:
    f.write("No.,x[mm],y[mm],z[mm],U (m/s),uu (m2/s2),V (m/s),vv (m2/s2),W (m/s),ww (m2/s2),"
            "Vs (m/s),Vs_UH (-),k (m2/s2)\n")
    for v in sr:
        f.write(",".join(f"{x:g}" for x in
                [int(v[0]), v[1], v[2], v[3], v[4], v[5], v[6], v[7], v[8], v[9], v[10], v[11], v[12]]) + "\n")
print(f"RS_caseD_S.csv: {len(sr)} points with full components")
