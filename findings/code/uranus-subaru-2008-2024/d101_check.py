"""Recount the fixed D101 comparison from the supplied tables using standard Python."""
from pathlib import Path
import csv, math
root = Path(__file__).resolve().parent

def read(name):
    with (root / ("d101_" + name + ".csv")).open(encoding="utf8") as f:
        return list(csv.DictReader(f))

def number(s):
    return float(s) if s else math.nan

tracks, stacks, trials = map(read, ["tracks", "stacks", "controls"])
models = {(r["fit"], r["orbit"]): r for r in read("orbits")}
days = ("Nov27", "Dec02", "Dec03")
orbits = ("D101", "A", "B")
assert len(trials) == 2049 and len(stacks) == 9 and len(models) == 6
assert [int(r["shift"]) for r in trials] == list(range(2049))
for row in trials[1:]:
    assert 3.24999 <= math.hypot(float(row["E"]), float(row["N"])) <= 7.85001
assert [sum(r["date"] == d for r in tracks) for d in days] == [36, 24, 25]
assert all(float(a["MJD_UTC"]) < float(b["MJD_UTC"]) for a, b in zip(tracks, tracks[1:]))
for r in stacks:
    key = r["date"] + "_" + r["orbit"]
    a = models[r["fit"], r["orbit"]]
    assert r["fit"] == ("joint" if r["date"] == "Nov27" else "Nov27")
    assert abs(float(a[r["date"] + "err"]) - float(r["error_arcsec"])) < 1e-5
    x = [number(row[key]) for row in trials]
    assert abs(x[0] - float(r["full"])) < 1e-5
    assert sum(math.isfinite(s) for s in x[1:]) == int(r["controls"])
    assert sum(s >= x[0] for s in x[1:]) == int(r["ge"])
    if r["reverse"]:
        assert abs(float(trials[0][key + "_rev"]) - float(r["reverse"])) < 1e-5
    if r["date"] != "Nov27":
        if r["orbit"] == "D101":
            assert min(float(r[k]) for k in ("first","last","odd","even")) > 3
        else:
            assert 7.23 < float(r["gain27p4"]) < 8.14

def difference(r):
    a = [[number(r[d + "_" + k]) for d in days[1:]] for k in orbits]
    if not all(math.isfinite(s) for pair in a for s in pair):
        return None
    short, left, right = map(min, a)
    return short - max(left, right), min(x - max(y,z) for x,y,z in zip(*a))

target = difference(trials[0])
control = [v for r in trials[1:] if (v := difference(r)) is not None]
assert len(control) == 1348
for i in (0, 1):
    count = sum(q[i] >= target[i] for q in control)
    assert count == 0
    print("December lead", round(target[i], 3), "matched by", count, "of", len(control))

def series(r):
    out = {}
    for k in orbits:
        for direction in ("", "_rev"):
            a = [number(r[d + "_" + k + direction]) for d in days]
            if all(map(math.isfinite, a)):
                for sign in (1, -1):
                    out[k, direction, sign] = min(sign * s for s in a)
    return out

ref = series(trials[0])
n = hits = 0
for r in trials[1:]:
    q = series(r)
    common = ref.keys() & q.keys()
    if common:
        n += 1
        hits += max(q[k] for k in common) >= max(ref[k] for k in common)
assert (hits, n) == (8, 1248)
print("Three-night comparison on matched support", hits, "of", n)

# Compare the shifted u24108b sky positions with the unshifted field.
motion = read("motion")
assert [int(row["field"]) for row in motion] == list(range(49))
assert sum(int(row["starts"]) for row in motion) == 61
assert sorted(round(math.hypot(number(r["east_as"]), number(r["north_as"]))) for r in motion) == [0] + [60] * 16 + [120] * 16 + [240] * 16
for row in motion:
    cost = sum(number(row["cost_" + str(i)]) for i in range(1, 6))
    assert abs(cost - number(row["profiles_chi"])) < 1.e-6
for key, expected, best in [("angles_chi", 1, 24), ("profiles_chi", 0, 18), ("floor_chi", 0, 18)]:
    hit = sum(number(row[key]) <= number(motion[0][key]) for row in motion[1:])
    assert hit == expected and min(motion[1:], key=lambda r: number(r[key]))["field"] == str(best)
    print(key, hit, "of 48 shifted sky positions fit as closely")
