"""
run_tests.py - one command that runs the whole test suite and builds the reports.
==============================================================================
    python run_tests.py

What it does:
  1. runs all tests with pytest (the local demo API is started automatically),
  2. creates output/report.html  - a detailed HTML report you can open in a browser,
  3. creates output/results.csv  - one row per test,
  4. creates output/test_summary_chart.png - pass / fail / skipped per feature,
  5. prints a short summary and exits with code 0 if everything passed.
"""

import csv
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"

COLORS = {"passed": "#4C9A6A", "failed": "#C8473D", "skipped": "#B8C0C7"}
ORDER = ["passed", "failed", "skipped"]


def run_pytest() -> int:
    OUT.mkdir(exist_ok=True)
    cmd = [sys.executable, "-m", "pytest"]
    print("Running:", " ".join(cmd), "\n")
    return subprocess.call(cmd, cwd=HERE)


def read_results():
    path = OUT / "results.csv"
    if not path.exists():
        sys.exit("No results.csv was produced - did pytest start correctly?")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def draw_chart(rows) -> Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    by_feature = defaultdict(lambda: defaultdict(int))
    for r in rows:
        by_feature[r["feature"]][r["outcome"]] += 1
    feature_order = ["Smoke", "Search", "Villa", "Login", "Booking", "External", "Other"]
    features = [f for f in feature_order if f in by_feature]

    total = len(rows)
    counts = {o: sum(1 for r in rows if r["outcome"] == o) for o in ORDER}
    pass_rate = 100 * counts["passed"] / total if total else 0

    fig, ax = plt.subplots(figsize=(9, 5.2))
    left = [0] * len(features)
    for outcome in ORDER:
        values = [by_feature[f][outcome] for f in features]
        bars = ax.barh(features[::-1], values[::-1], left=left[::-1], color=COLORS[outcome],
                       label=outcome.capitalize(), height=0.62, edgecolor="white")
        for bar, v in zip(bars, values[::-1]):
            if v:
                ax.text(bar.get_x() + bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
                        str(v), ha="center", va="center", color="white", fontweight="bold")
        left = [a + b for a, b in zip(left, values)]

    ax.set_xlabel("Number of tests")
    ax.set_title("API test results by feature", loc="left", fontweight="bold", pad=26, fontsize=14)
    ax.text(0, 1.02, f"{total} tests  |  {counts['passed']} passed  |  {counts['failed']} failed  |  "
            f"{counts['skipped']} skipped  |  pass rate {pass_rate:.0f}%",
            transform=ax.transAxes, color="#5B6872", fontsize=10.5)
    ax.legend(ncol=3, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.24))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", color="#E3E8EC")
    ax.set_axisbelow(True)
    ax.xaxis.get_major_locator().set_params(integer=True)
    fig.tight_layout()
    path = OUT / "test_summary_chart.png"
    fig.savefig(path, dpi=200)
    plt.close(fig)
    return path


def main() -> int:
    code = run_pytest()
    rows = read_results()
    chart = draw_chart(rows)
    total = len(rows)
    passed = sum(r["outcome"] == "passed" for r in rows)
    failed = sum(r["outcome"] == "failed" for r in rows)
    skipped = sum(r["outcome"] == "skipped" for r in rows)
    print("\n" + "=" * 60)
    print(f"SUMMARY: {total} tests | {passed} passed | {failed} failed | {skipped} skipped")
    print("=" * 60)
    for r in rows:
        if r["outcome"] == "failed":
            print("  FAILED:", r["test"])
    print("HTML report :", OUT / "report.html")
    print("Results CSV :", OUT / "results.csv")
    print("Chart       :", chart)
    return 0 if failed == 0 and code in (0, 5) else 1


if __name__ == "__main__":
    sys.exit(main())
