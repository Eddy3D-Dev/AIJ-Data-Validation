# Served as cases/E/source/ by scripts/build_api.py. Verbatim from Eddy3D testing/aij-caseE/export_caseE.py (the extraction
# Eddy3D's Case E fixtures were scored with); keep the two in step.
"""
AIJ UWE Case E (Niigata) -> Eddy3D validation reference set.

The benchmark repository's `case-e/` folder holds case-e.3dm, LF_caseE.xls, MP_caseE.png, a ghx and
Zenodo's readme, but not the AF_/RS_/BD_caseE files the readme describes. The Zenodo record does ship
them — and they are worse sources: its RS_caseE.csv is the workbook rounded to two decimals, and its
BD_caseE.stl is model scale (x250), not watertight, with point 50 0.17 m inside a wall. This script
therefore derives the reference set from the two full-precision files instead:

  case-e.3dm           geometry, FULL SCALE metres (Settings.ModelUnitSystem == Meters),
                       +x = East, +y = North (the compass rose of MP_caseE.png).
                       Layers used: `buildings` (the existing stock, A/B/C lots already empty) and
                       `buildings_new_construction` (exactly A = 60 m, B = C = 18 m).
                       Excluded: `probes` (hand-placed spheres, median 2.3 m / max 21 m off the
                       workbook points), `terrain_*` (a flat 5 km plate) and the raw map import.
  LF_caseE.xls         'Geometry&Points' (80 points, "Unit : m in actual scale", "Origin : center of
                       the reproducing area"), 'Inflow' (z/ZR, U/UR, k/UR^2; ZR = 250 m, UR = 7.8 m/s),
                       'Results (Before Construction)' / '(After Construction)' (80 x 16 directions).

Writes into <out>/:
  BD_caseE_bc.stl    before construction  (`buildings`)                              8,400 facets
  BD_caseE_ac.stl    after construction   (`buildings` + `buildings_new_construction`) 8,436 facets
  MP_caseE.csv       no, x (m), y (m), z (m)      z = 2.0 m (0.008 m model at 1:250)
  AF_caseE.csv       z (m), U (m/s), k (m2/s2)    de-normalised with ZR = 250 m, UR = 7.8 m/s
  RS_caseE.csv       no, x, y, z, bc_N..bc_NNW, ac_N..ac_NNW   (80 rows; ReferenceTable reads it)
  RS_caseE_long.csv  no, case, wind_direction, wind_deg, x, y, z, velocity_ratio  (2,560 rows)

and REFUSES to write unless the frame is self-consistent: 0 of the 80 workbook points under an
existing building, every one of the 8 candidate mirrors/turns putting >= 15 inside (the control),
and all 2,560 ratios integer multiples of 0.0198204 (U_ref = 0.504531 UR = 3.9353 m/s at 15.9 m).

Run:  python export_caseE.py "<benchmark repo>/case-e" "<validation root>/reference/aij_E"
Needs: rhino3dm (8.35), xlrd (2.0, the workbook is BIFF .xls), numpy. No Rhino.
"""
import os
import sys

import numpy as np
import rhino3dm as r3
import xlrd

SRC = sys.argv[1] if len(sys.argv) > 1 else r"C:/Eddy3DRel/aij/case-e"
OUT = sys.argv[2] if len(sys.argv) > 2 else r"C:/Eddy3DVal/reference/aij_E"

DIRS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
MEAS_Z = 2.0      # m, the tunnel's 0.008 m at 1:250
ZR_FULL = 250.0   # m, boundary-layer height (sheet 'Inflow', NOTE 1)
UR = 7.8          # m/s, reference velocity at ZR (NOTE 2)
QUANTUM = 0.0198204
UREF_OVER_UR = 0.504531


def triangles(model, layer_names):
    """Triangles (n, 3, 3) of every Mesh on the named layers; quads split; other geometry ignored."""
    layer = {L.Index: L.Name for L in model.Layers}
    out = []
    for o in model.Objects:
        if layer.get(o.Attributes.LayerIndex) not in layer_names:
            continue
        g = o.Geometry
        if type(g).__name__ != "Mesh":
            continue
        V = [(g.Vertices[i].X, g.Vertices[i].Y, g.Vertices[i].Z) for i in range(len(g.Vertices))]
        for fi in range(len(g.Faces)):
            idx = list(g.Faces[fi])
            if len(idx) == 4 and idx[2] == idx[3]:
                idx = idx[:3]
            if len(idx) == 3:
                out.append([V[idx[0]], V[idx[1]], V[idx[2]]])
            elif len(idx) == 4:
                out.append([V[idx[0]], V[idx[1]], V[idx[2]]])
                out.append([V[idx[0]], V[idx[2]], V[idx[3]]])
    return np.asarray(out, dtype=float)


def write_stl(path, tris, name):
    with open(path, "w", newline="\n") as f:
        f.write(f"solid {name}\n")
        for t in tris:
            n = np.cross(t[1] - t[0], t[2] - t[0])
            ln = np.linalg.norm(n)
            n = n / ln if ln > 0 else n
            f.write(f"  facet normal {n[0]:.9g} {n[1]:.9g} {n[2]:.9g}\n    outer loop\n")
            for v in t:
                f.write(f"      vertex {v[0]:.9g} {v[1]:.9g} {v[2]:.9g}\n")
            f.write("    endloop\n  endfacet\n")
        f.write(f"endsolid {name}\n")


def roofs(tris):
    """The horizontal facets above the ground, projected to the plan."""
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ln[ln == 0] = 1
    return tris[(np.abs(n[:, 2] / ln) > 0.99) & (tris[:, :, 2].mean(1) > 0.5)]


def count_inside(roof_tris, pts):
    a = roof_tris[:, 0, :2]; b = roof_tris[:, 1, :2]; c = roof_tris[:, 2, :2]
    v0 = b - a; v1 = c - a
    den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
    ok = np.abs(den) > 1e-12
    inside = 0
    for p in pts:
        v2 = p - a
        u = v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]
        w = v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]
        with np.errstate(invalid="ignore", divide="ignore"):
            uu = u / den; ww = w / den
        if (ok & (uu >= -1e-9) & (ww >= -1e-9) & (uu + ww <= 1 + 1e-9)).any():
            inside += 1
    return inside


def main():
    os.makedirs(OUT, exist_ok=True)
    model = r3.File3dm.Read(os.path.join(SRC, "case-e.3dm"))
    assert str(model.Settings.ModelUnitSystem) == "UnitSystem.Meters", model.Settings.ModelUnitSystem
    bc = triangles(model, {"buildings"})
    new = triangles(model, {"buildings_new_construction"})
    ac = np.concatenate([bc, new])
    assert bc.shape == (8400, 3, 3) and new.shape == (36, 3, 3), (bc.shape, new.shape)
    assert abs(bc[:, :, 2].max() - 30.0) < 1e-6 and abs(new[:, :, 2].max() - 60.0) < 1e-6
    assert sorted(set(np.round(new[:, :, 2].max(1), 3))) == [0.0, 18.0, 60.0]

    wb = xlrd.open_workbook(os.path.join(SRC, "LF_caseE.xls"))
    gp = wb.sheet_by_name("Geometry&Points")
    assert "actual scale" in gp.cell_value(1, 4) and "center" in gp.cell_value(2, 4).lower(), "the sheet's own unit/origin notes"
    MP = np.array([[gp.cell_value(r, 1), gp.cell_value(r, 2), gp.cell_value(r, 3)] for r in range(2, 82)])
    assert MP.shape == (80, 3) and (MP[:, 0] == np.arange(1, 81)).all()
    inf = wb.sheet_by_name("Inflow")
    P = np.array([[inf.cell_value(r, 1), inf.cell_value(r, 2), inf.cell_value(r, 3)] for r in range(2, 14)])
    assert P.shape == (12, 3) and (np.diff(P[:, 0]) > 0).all() and P[-1, 0] == 1.0 and P[-1, 1] == 1.0
    res = {}
    for state, sheet in (("bc", "Results (Before Construction)"), ("ac", "Results (After Construction)")):
        s = wb.sheet_by_name(sheet)
        assert [s.cell_value(2, c) for c in range(2, 18)] == DIRS, sheet
        assert "15.9m" in s.cell_value(1, 2), "normalised by the inflow at 15.9 m"
        res[state] = np.array([[s.cell_value(r, c) for c in range(2, 18)] for r in range(3, 83)])
        assert res[state].shape == (80, 16)

    # ---- the frame: the workbook points against the 3dm footprints, every candidate transform
    pts = MP[:, 1:3]
    bcr = roofs(bc)
    cands = {"identity": np.eye(2), "mirror x": np.diag([-1, 1]), "mirror y": np.diag([1, -1]),
             "rot 90": np.array([[0, -1], [1, 0]]), "rot 180": -np.eye(2), "rot 270": np.array([[0, 1], [-1, 0]]),
             "transpose": np.array([[0, 1], [1, 0]]), "anti-transpose": np.array([[0, -1], [-1, 0]])}
    for name, M in cands.items():
        inside = count_inside(bcr, pts @ M.T)
        print(f"  frame {name:15s}: {inside}/80 workbook points under an existing building")
        if name == "identity":
            assert inside == 0, "the workbook points must be in open space in the 3dm frame"
        else:
            assert inside >= 15, f"{name}: the control must put points inside buildings"
    assert count_inside(roofs(new), pts) == 0, "no point under A, B or C"

    # ---- the normalisation the data implies
    allv = np.concatenate([res["bc"].ravel(), res["ac"].ravel()])
    levels = allv * UREF_OVER_UR / 0.01
    assert np.abs(levels - np.round(levels)).max() < 1e-4, "every ratio is U/UR at 0.01 steps over 0.504531"
    assert np.abs(allv / QUANTUM - np.round(allv / QUANTUM)).max() < 1e-3

    # ---- write
    write_stl(os.path.join(OUT, "BD_caseE_bc.stl"), bc, "buildings_before_construction")
    write_stl(os.path.join(OUT, "BD_caseE_ac.stl"), ac, "buildings_after_construction")
    with open(os.path.join(OUT, "MP_caseE.csv"), "w", newline="\n") as f:
        f.write("no,x (m),y (m),z (m)\n")
        for no, x, y in MP:
            f.write(f"{int(no)},{x:g},{y:g},{MEAS_Z:g}\n")
    with open(os.path.join(OUT, "AF_caseE.csv"), "w", newline="\n") as f:
        f.write("z (m),U (m/s),k (m2/s2)\n")
        for zn, un, kn in P:
            f.write(f"{zn * ZR_FULL:g},{un * UR:g},{kn * UR * UR:g}\n")
    with open(os.path.join(OUT, "RS_caseE.csv"), "w", newline="\n") as f:
        f.write("no,x (m),y (m),z (m)," + ",".join(f"bc_{d}" for d in DIRS) + "," + ",".join(f"ac_{d}" for d in DIRS) + "\n")
        for i in range(80):
            f.write(f"{int(MP[i, 0])},{MP[i, 1]:g},{MP[i, 2]:g},{MEAS_Z:g},"
                    + ",".join(f"{v:.6f}" for v in res["bc"][i]) + "," + ",".join(f"{v:.6f}" for v in res["ac"][i]) + "\n")
    with open(os.path.join(OUT, "RS_caseE_long.csv"), "w", newline="\n") as f:
        f.write("no,case,wind_direction,wind_deg,x (m),y (m),z (m),velocity_ratio\n")
        for state in ("bc", "ac"):
            for j, d in enumerate(DIRS):
                for i in range(80):
                    f.write(f"{int(MP[i, 0])},{state},{d},{j * 22.5:g},{MP[i, 1]:g},{MP[i, 2]:g},{MEAS_Z:g},{res[state][i, j]:.6f}\n")
    print(f"wrote {OUT}: 2 STLs ({len(bc)} / {len(ac)} facets), MP (80), AF (12), RS (80 x 32), RS_long (2560)")


if __name__ == "__main__":
    main()
