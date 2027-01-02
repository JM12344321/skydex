"""Check the October 17 D101 tables and repeat the native time-order test.

Run with Python 3 and NumPy. This starts from derived measurements.
"""
import csv
from pathlib import Path
import numpy as np


def read(name):
    path = Path(__file__).with_name("oct17_" + name + ".csv")
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader(source))


def count(scores, threshold):
    return sum(float(v) >= threshold for v in scores if v)


def main():
    frames = read("frames")
    assert len({f["frame"] for f in frames}) == len(frames) == 17
    assert all(f["filter"] == "W-J-VR" and float(f["exptime"]) == 400 for f in frames)
    t = np.array([float(r["mjd"]) for r in frames])
    assert np.all(np.diff(t) > 0) and abs(t.mean() - 54390.3632665) < 1e-8
    paths = read("all_paths")
    assert len(set(p["label"] for p in paths)) == 391
    controls = read("controls")
    assert [int(r["shift"]) for r in controls] == list(range(2561))
    new = controls[513:]
    x = np.array([float(r["east"]) for r in new])
    y = np.array([float(r["north"]) for r in new])
    assert np.all((np.hypot(x, y) >= 4) & (np.hypot(x, y) <= 17))
    for mode, expected in [("local", (1616, 2012)), ("joint", (1432, 128))]:
        obs = {p["motion"]: p for p in paths
               if p["label"] == "664_59" and p["mode"] == mode}
        p = obs["f"]
        fixed = float(p["all"])
        assert np.isclose(fixed, float(p["net"]) / float(p["scatter"]))
        assert float(obs["r"]["all"]) < 0 < fixed
        assert all(float(p[k]) > 0 for k in ("early", "late", "even", "odd"))
        weak = min(float(p[k]) for k in
                   ("early_to_late", "late_to_early", "even_to_odd", "odd_to_even"))
        assert weak == float(p["weakest"])
        assert (float(p["dE"]), float(p["dN"])) == (0.4, 0.2)
        fixed_count = count([r["fixed"] for r in new], fixed)
        transfer_count = count([r["transfer"] for r in new], weak)
        assert (fixed_count, transfer_count) == expected
        assert fixed_count > 0.01 * len(new) and transfer_count > 0.01 * len(new)
        dropped = [float(r["retained_z"]) for r in read("deletions")
                   if r["mode"] == mode and r["role"] == "science"]
        assert len(dropped) == 17 and min(dropped) > 0
        print(f"{mode} fixed {fixed:+.2f}, minimum after omission {min(dropped):+.2f}, "
              f"full search {fixed_count}/2048, transfer {transfer_count}/2048")
        for q in read("plants"):
            if q["mode"] == mode:
                assert int(q["supported"]) + int(q["masked"]) == int(q["attempted"])
                assert int(q["passed"]) <= int(q["fixed_ge3"]) <= int(q["supported"])

    # Recount distinct translations from the retained passing placements.
    hits = [r for r in read("coherent_hits") if r["benchmark"] == "664_59"
            and r["positive"] == "True" and r["group"] != "746B"]
    for low, high, expected in [(1, 513, (8, 8)), (513, 2561, (10, 9))]:
        selected = [r for r in hits if low <= int(r["shift"]) < high]
        shifts = {r["shift"] for r in selected}
        close = {r["shift"] for r in selected if np.hypot(float(r["E"]), float(r["N"])) < 1}
        assert (len(shifts), len(close)) == expected
        print(f"Same path {len(shifts)}/{high-low}, within 1 arcsec {len(close)}")

    # Retain the frame and location indices of the original 17-by-17 matrices.
    mat = np.empty((2, 3, 17, 17))
    mat.fill(np.nan)
    for r in read("matrix"):
        i = ["f", "r"].index(r["motion"])
        j = ["fixed", "gridfit", "prior"].index(r["site"])
        mat[i, j, int(r["frame_index"])] = [float(r[f"location_{k}"]) for k in range(17)]
    assert np.isfinite(mat).all()
    z = mat - mat.mean(axis=-1, keepdims=True)
    z -= z.mean(axis=-2, keepdims=True)
    z /= np.sqrt((z*z).sum(axis=(-2, -1), keepdims=True) / 16)
    actual = np.trace(z, axis1=-2, axis2=-1)
    permutations = np.random.default_rng(17102007).random((8191, 17)).argsort(axis=1)
    trial = z[:, :, np.arange(17), permutations].sum(axis=-1)
    maxima = abs(trial).max(axis=(0, 1))
    for j, site in enumerate(["fixed", "gridfit", "prior"]):
        row = next(v for v in read("native") if v["group"] == "all" and v["position"] == site)
        assert np.allclose(actual[:, j], [float(row["z"]), float(row["reverse"])], atol=1e-5)
        ge = int((maxima >= actual[0, j]).sum())
        assert ge == int(row["menu_order_ge"])
        print(f"Detector {site} forward {actual[0,j]:+.2f}, reverse {actual[1,j]:+.2f}, "
              f"three-site timing {ge}/8191")
    print("D101 remains a candidate. No October 17 position was added to the orbit.")


if __name__ == "__main__":
    main()
