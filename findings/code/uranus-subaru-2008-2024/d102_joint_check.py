"""Check four D102 periods and the sky residuals at the four proposed positions.

The states use ICRF axes relative to the Uranus system barycentre. The sky
directions already include the observer and light travel time. This checks
the tabulated geometry only. It does not repeat the integration, orbit
selection or image processing. No proposed position is promoted to astrometry.
"""

import csv
import sys
from collections import Counter
from math import cos, degrees, hypot, isclose, pi, radians, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLUTIONS = ("endpoint", "trial_2004", "joint", "omit_2004_2007")
DATES = ("2004-09-15", "2004-09-16", "2007-10-16", "2007-10-17")


def read(table):
    with (HERE / f"d102_joint_{table}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(row, key, value):
    if not isclose(value, float(row[key]), abs_tol=1e-8, rel_tol=0):
        raise ValueError(f"{row['solution']} {key} differs from {value}")


def period(row):
    r = sqrt(sum(float(row[k + "_au"]) ** 2 for k in "xyz"))
    v2 = sum(float(row["v" + k + "_au_d"]) ** 2 for k in "xyz")
    gm = float(row["gm_au3_d2"])
    a = 1 / (2 / r - v2 / gm)
    return 2 * pi * sqrt(a ** 3 / gm)


def residual(row):
    # Project the calculated unit direction onto the east and north
    # vectors at the proposed direction. Positive values are C minus O.
    da = radians(float(row["predicted_ra_deg"]) - float(row["proposed_ra_deg"]))
    d = radians(float(row["predicted_dec_deg"]))
    d0 = radians(float(row["proposed_dec_deg"]))
    east = degrees(cos(d) * sin(da)) * 3600
    north = degrees(sin(d) * cos(d0) - cos(d) * sin(d0) * cos(da)) * 3600
    radial = hypot(east, north)
    check(row, "east_arcsec", east)
    check(row, "north_arcsec", north)
    check(row, "radial_arcsec", radial)
    return radial


def check_scores():
    """Recount matched exposures and gains from saved fits and control trials."""
    nights = read("nights")
    times = read("shutters")
    trials = read("controls")
    if len(times) != 451 or len(trials) != 1025:
        raise ValueError("Incomplete shutter or control table")
    counts = Counter(row["utc_date"] for row in times)
    if len(counts) != 10 or len({row["mjd_947"] for row in times}) != 451:
        raise ValueError("Expected ten nights with distinct shutter midpoints")
    for row in times:
        if row["mjd_947"] != row["mjd_1138"]:
            raise ValueError("Exposure lists differ")
    for branch in ("947", "1138"):
        def group(kind):
            return [r for r in nights if r["family"] == branch and r["fit"] == kind]

        matched = group("same")
        if len(matched) != 10 or {r["utc_date"]: int(r["frames"]) for r in matched} != counts:
            raise ValueError("Nightly counts differ from the shutter list")
        baseline = group("end")
        if len(baseline) != 5 or sum(int(r["frames"]) for r in baseline) != 242:
            raise ValueError("Endpoint list differs")
        total = lambda group: sum(float(r["log_score"]) for r in group)
        gain = total(matched) - total(baseline)
        if not isclose(gain, float(trials[0]["gain_" + branch]), abs_tol=1e-7):
            raise ValueError("Central score disagrees with the night table")
        held = group("omit_2004_2007")
        for row in held:
            expected = row["utc_date"][:4] not in {"2004", "2007"}
            if expected != bool(int(row["training"])):
                raise ValueError("Omission flag disagrees with date")
        if len(held) != len(group("joint")) or not held:
            raise ValueError("Incomplete two-year holdout")
        print(f"{branch} d    matched gain {gain:+.5f}    omitted fit {held[0]['period_d']} d")

    for i, row in enumerate(trials):
        # Each trial shares the displacement across both branches.
        if int(row["trial"]) != i:
            raise ValueError("Out-of-order displacements")
        for year in ("2004", "2007", "2010", "2024"):
            radius = hypot(*(float(row[f"{year}_{j}_arcsec"]) for j in "EN"))
            if (i == 0 and radius != 0) or (i > 0 and not 6 <= radius <= 12):
                raise ValueError("Unexpected displacement")
    def best(row):
        return max(float(row["gain_947"]), float(row["gain_1138"]))

    target = best(trials[0])
    controls = trials[1:]
    full = [r for r in controls if r["supported_947"] == r["supported_1138"] == "5"]
    for sample in (controls, full):
        ge = sum(best(r) >= target for r in sample)
        print(f"Either family reached the target in {ge}/{len(sample)}, maximum {max(map(best, sample)):.5f}")
    if len(full) != 951 or max(map(best, controls)) >= target:
        raise ValueError("Local ranks changed")

    def lead(row):
        return float(row["gain_947"]) - float(row["gain_1138"])

    print(f"Gain difference {lead(trials[0]):+.5f}, largest displaced difference {max(map(lead, controls)):+.5f}")
    if lead(trials[0]) <= max(map(lead, controls)):
        raise ValueError("Control margin changed")

    additional = [r for r in nights if r["fit"] == "same" and r["role"] == "other"]
    by_date = {(r["utc_date"], r["family"]): float(r["contrast"]) for r in additional}
    days = sorted({r["utc_date"] for r in additional})
    if len(days) != 5 or len(by_date) != 10:
        raise ValueError("Expected five matched dates beyond the endpoints")
    for day in days:
        short, long = (by_date[day, k] for k in ("947", "1138"))
        if short <= long:
            raise ValueError(f"Ordering changed on {day}")
        print(f"{day}    matched contrast {short:+.2f} vs {long:+.2f}")

    forecasts = read("forecasts")
    if len(forecasts) != len(trials):
        raise ValueError("Incomplete seasonal controls")
    for row, trial in zip(forecasts, trials):
        for key in ("trial", *(k for k in row if k.endswith("_arcsec"))):
            if row[key] != trial[key]:
                raise ValueError("Forecast and matched offsets differ")
    for group, expected in (("2004", 0), ("2007", 26), ("2010", 34), ("2007_both", 132)):
        def pair(r):
            return float(r[group + "_947"]), float(r[group + "_1138"])
        short, long = pair(forecasts[0])
        ge = sum(max(pair(row)) >= max(short, long) for row in forecasts[1:])
        if ge != expected or short <= long:
            raise ValueError(f"Forecast rank changed for {group}")
        print(f"{group}    withheld log scores {short:+.2f} vs {long:+.2f}, controls {ge}/{len(controls)}")


def check_timing():
    """Optional NumPy replay of the shutter permutations, including block shuffles."""
    import numpy as np

    tables = {}
    for row in read("timing"):
        key = row["utc_date"], row["family"]
        matrix = tables.setdefault(key, [])
        if len(matrix) + 1 != int(row["shutter"]):
            raise ValueError("Unexpected shutter order")
        matrix.append([float(row[f"position_{j+1}"]) for j in range(int(row["n"]))])
    if len(tables) != 10:
        raise ValueError("Missing timing tests")
    for key, matrix in sorted(tables.items()):
        a = np.asarray(matrix)
        n = len(a)
        if a.shape != (n, n) or not np.all(np.isfinite(a)):
            raise ValueError("Invalid shutter matrix")
        x = np.arange(n)
        rng = np.random.default_rng(122004 + n)
        random = rng.random((16384, n)).argsort(axis=1)
        groups = [x[i:i+4] for i in range(0, n, 4)]
        orders = rng.random((16384, len(groups))).argsort(axis=1)
        blocks = np.array([np.concatenate([groups[j] for j in seq]) for seq in orders])
        def count(idx):
            return int(np.count_nonzero(a[x, idx].sum(axis=1) >= a.trace() - 1e-10))
        result = count(random), count(blocks)
        published = {("2004-09-16", "947"): (44, 17), ("2007-10-17", "947"): (2, 159)}
        if key in published and result != published[key]:
            raise ValueError(f"Timing ranks changed for {key}")
        print(*key, "shuffles reaching observed sum out of 16384, individual and block", *result)


def main():
    states = read("states")
    predictions = read("predictions")
    if tuple(r["solution"] for r in states) != SOLUTIONS or len(predictions) != 16:
        raise ValueError("Expected four states with four sky predictions each")
    targets = set()
    errors = {}
    print("solution          period (d)    radial RMS (arcsec)")
    for state in states:
        name = state["solution"]
        p = period(state)
        check(state, "period_d", p)
        rows = [r for r in predictions if r["solution"] == name]
        if tuple(r["utc"][:10] for r in rows) != DATES:
            raise ValueError(f"Missing or misordered dates for {name}")
        targets.add(tuple((r["utc"], r["site"], r["proposed_ra_deg"],
                           r["proposed_dec_deg"]) for r in rows))
        rms = sqrt(sum(residual(r) ** 2 for r in rows) / len(rows))
        check(state, "rms_arcsec", rms)
        errors[name] = (rms, max(float(r["radial_arcsec"]) for r in rows))
        print(f"{name:16}  {p:10.6f}    {rms:10.6f}")
    if len(targets) != 1:
        raise ValueError("Solutions use different proposed positions")
    rms, worst = errors["omit_2004_2007"]
    reduction = 100 * (1 - rms / errors["endpoint"][0])
    print(f"With both years omitted, RMS falls {reduction:.1f}% and the maximum miss is {worst:.4f} arcsec")
    check_scores()
    if "--timing" in sys.argv:
        check_timing()


if __name__ == "__main__":
    main()
