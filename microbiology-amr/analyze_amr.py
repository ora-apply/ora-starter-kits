"""
analyze_amr.py  -  Beginner microbiology / AMR mini-project
==========================================================
Reads a real public dataset of E. coli antibiotic susceptibility tests
(MIC values + S/I/R interpretation, 61 isolates x 17 antibiotics) and:

  1. prints summary statistics,
  2. writes summary tables (CSV) into the output/ folder,
  3. draws 3 clean, publication-style charts (PNG, 300 dpi) into output/.

Run it from this folder:
    python analyze_amr.py            (Windows)
    python3 analyze_amr.py           (Mac / Linux)

Only needs:  pandas, matplotlib
"""

from pathlib import Path
import re
import sys

import pandas as pd
import matplotlib

matplotlib.use("Agg")  # save files without opening a window
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ---------------------------------------------------------------------------
# 1. Settings - change these to explore the data (great place to start!)
# ---------------------------------------------------------------------------
HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "data" / "ecoli_amr_mic.csv"
OUT_DIR = HERE / "output"

# Antibiotics shown in the MIC distribution chart (Figure 2)
MIC_ANTIBIOTICS = ["ciprofloxacin", "tetracycline", "ampicillin", "meropenem"]

# Antibiotic -> antimicrobial CATEGORY (Magiorakos et al. 2012, Clin Microbiol Infect 18:268).
# Used for the multidrug-resistance (MDR) definition: MDR = resistant (R) to at least
# one agent in 3 or more categories.
CATEGORY = {
    "ampicillin": "Penicillins",
    "ampicillin/sulbactam": "Penicillins + beta-lactamase inhibitor",
    "cefotaxime": "Extended-spectrum cephalosporins",
    "ceftazidime": "Extended-spectrum cephalosporins",
    "ceftazidime/avibactam": "Extended-spectrum cephalosporins",
    "ertapenem": "Carbapenems",
    "meropenem": "Carbapenems",
    "amikacin": "Aminoglycosides",
    "streptomycin": "Aminoglycosides",
    "ciprofloxacin": "Fluoroquinolones",
    "nalidixic acid": "Fluoroquinolones",
    "sulfamethoxazole/trimethoprim": "Folate pathway inhibitors",
    "tetracycline": "Tetracyclines",
    "tigecycline": "Glycylcyclines",
    "chloramphenicol": "Phenicols",
    "colistin": "Polymyxins",
    "azithromycin": "Macrolides",
}

# Colour-blind friendly palette
COL_S = "#4C9A6A"   # susceptible - green
COL_I = "#E8B84B"   # intermediate - amber
COL_R = "#C8473D"   # resistant - red
COL_INK = "#22303C"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.labelcolor": COL_INK,
    "axes.edgecolor": "#8A96A0",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": COL_INK,
    "ytick.color": COL_INK,
    "text.color": COL_INK,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})

SOURCE_NOTE = ("Data: 61 E. coli isolates, rabbit farms, Sichuan, China (Hu et al. 2025, "
               "Front Cell Infect Microbiol, doi:10.3389/fcimb.2025.1663852), via BV-BRC. CLSI M100.")


def pretty(name: str) -> str:
    """'sulfamethoxazole/trimethoprim' -> 'Sulfamethoxazole/trimethoprim'."""
    return name[0].upper() + name[1:]


def mic_to_log2(mic: str):
    """Turn an MIC text like '<=0.25', '>32' or '8/152' into a log2 number for plotting.

    Returns (log2_value, censored) where censored is '<=', '>' or ''.
    For combination drugs (e.g. 8/152) only the first number is used.
    """
    text = str(mic).strip()
    m = re.match(r"^(<=|>=|<|>)?\s*([0-9.]+)", text)
    if not m:
        return None, ""
    sign = m.group(1) or ""
    import math
    return math.log2(float(m.group(2))), sign


def log2_label(v: float) -> str:
    x = 2 ** v
    return f"{x:g}"


# ---------------------------------------------------------------------------
# 2. Load and check the data
# ---------------------------------------------------------------------------
def load_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        sys.exit(f"Could not find the data file: {DATA_FILE}")
    df = pd.read_csv(DATA_FILE, dtype=str)
    needed = {"isolate", "antibiotic", "mic_mg_L", "interpretation"}
    missing = needed - set(df.columns)
    if missing:
        sys.exit(f"The data file is missing columns: {sorted(missing)}")
    df["category"] = df["antibiotic"].map(CATEGORY).fillna("Other")
    return df


# ---------------------------------------------------------------------------
# 3. Summary statistics
# ---------------------------------------------------------------------------
def resistance_table(df: pd.DataFrame) -> pd.DataFrame:
    counts = (df.groupby(["antibiotic", "interpretation"]).size()
                .unstack(fill_value=0)
                .reindex(columns=["S", "I", "R"], fill_value=0))
    counts["n_tested"] = counts.sum(axis=1)
    counts["percent_R"] = (100 * counts["R"] / counts["n_tested"]).round(1)
    counts["percent_I"] = (100 * counts["I"] / counts["n_tested"]).round(1)
    counts["percent_S"] = (100 * counts["S"] / counts["n_tested"]).round(1)
    counts = counts.sort_values(["percent_R", "percent_I"], ascending=False)
    counts.index.name = "antibiotic"
    return counts.reset_index()


def mdr_table(df: pd.DataFrame) -> pd.DataFrame:
    r = df[df["interpretation"] == "R"]
    n_ab = df.groupby("isolate")["antibiotic"].nunique().rename("antibiotics_tested")
    n_r = r.groupby("isolate")["antibiotic"].nunique().rename("antibiotics_R")
    n_cat = r.groupby("isolate")["category"].nunique().rename("categories_R")
    t = pd.concat([n_ab, n_r, n_cat], axis=1).fillna(0).astype(int).reset_index()
    t["MDR"] = t["categories_R"] >= 3
    return t.sort_values(["categories_R", "antibiotics_R"], ascending=False)


# ---------------------------------------------------------------------------
# 4. Charts
# ---------------------------------------------------------------------------
def fig1_resistance_by_antibiotic(tab: pd.DataFrame, n_isolates: int) -> Path:
    tab = tab.iloc[::-1]  # highest resistance on top
    fig, ax = plt.subplots(figsize=(9, 7))
    y = range(len(tab))
    left = pd.Series(0.0, index=tab.index)
    for col, color, label in [("percent_S", COL_S, "Susceptible (S)"),
                              ("percent_I", COL_I, "Intermediate (I)"),
                              ("percent_R", COL_R, "Resistant (R)")]:
        ax.barh(list(y), tab[col], left=left.values, color=color, label=label,
                height=0.72, edgecolor="white", linewidth=0.6)
        left = left + tab[col]
    for i, (_, row) in enumerate(tab.iterrows()):
        ax.text(101.5, i, f"{row['percent_R']:.0f}% R", va="center", fontsize=9.5,
                color=COL_R if row["percent_R"] > 0 else "#6B7780",
                fontweight="bold" if row["percent_R"] >= 50 else "normal")
    ax.set_yticks(list(y))
    ax.set_yticklabels([pretty(a) for a in tab["antibiotic"]])
    ax.set_xlim(0, 112)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Share of isolates (%)")
    ax.set_title("Antibiotic susceptibility of E. coli isolates", loc="left", pad=26)
    ax.text(0, 1.015, f"{n_isolates} isolates tested against {len(tab)} antibiotics",
            transform=ax.transAxes, fontsize=10, color="#5B6872")
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(0.45, -0.16), frameon=False)
    ax.grid(axis="x", color="#E3E8EC", zorder=0)
    ax.set_axisbelow(True)
    fig.text(0.01, 0.005, SOURCE_NOTE, fontsize=7.5, color="#6B7780")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    path = OUT_DIR / "fig1_resistance_by_antibiotic.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def fig2_mic_distribution(df: pd.DataFrame) -> Path:
    antibiotics = [a for a in MIC_ANTIBIOTICS if a in set(df["antibiotic"])]
    fig, axes = plt.subplots(1, len(antibiotics), figsize=(3.3 * len(antibiotics), 4.8),
                             sharey=True)
    if len(antibiotics) == 1:
        axes = [axes]
    colors = {"S": COL_S, "I": COL_I, "R": COL_R}
    for ax, ab in zip(axes, antibiotics):
        sub = df[df["antibiotic"] == ab].copy()
        parsed = sub["mic_mg_L"].map(mic_to_log2)
        sub["log2"] = [p[0] for p in parsed]
        sub["cens"] = [p[1] for p in parsed]
        sub = sub.dropna(subset=["log2"])
        levels = sorted(sub["log2"].unique())
        # stacked bars: one bar per MIC level, split by S / I / R
        pos = {lvl: i for i, lvl in enumerate(levels)}  # equal spacing between MIC levels
        for lvl in levels:
            bottom = 0
            for interp in ["S", "I", "R"]:
                k = int(((sub["log2"] == lvl) & (sub["interpretation"] == interp)).sum())
                if k:
                    ax.bar(pos[lvl], k, bottom=bottom, width=0.7, color=colors[interp],
                           edgecolor="white", linewidth=0.6, zorder=3)
                    bottom += k
            total = int((sub["log2"] == lvl).sum())
            ax.text(pos[lvl], total + 0.8, str(total), ha="center", va="bottom", fontsize=8.5,
                    color="#5B6872")
        ax.set_xticks(range(len(levels)))
        ax.set_xticklabels([log2_label(v) for v in levels], rotation=45, ha="right")
        ax.set_xlim(-0.6, len(levels) - 0.4)
        cens = sorted(set(sub.loc[sub["cens"] != "", "mic_mg_L"]))
        note = ("Censored values: " + ", ".join(cens)) if cens else "All MICs exact"
        ax.set_title(pretty(ab), fontsize=12)
        ax.set_xlabel("MIC (mg/L)\n" + note, fontsize=9)
        ax.grid(axis="y", color="#EEF1F3", zorder=0)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Number of isolates")
    top = max(a.get_ylim()[1] for a in axes) + 2
    for a in axes:
        a.set_ylim(0, top)
    handles = [Patch(color=COL_S, label="Susceptible (S)"),
               Patch(color=COL_I, label="Intermediate (I)"),
               Patch(color=COL_R, label="Resistant (R)")]
    fig.legend(handles=handles, ncol=3, loc="lower center", frameon=False,
               bbox_to_anchor=(0.5, 0.035))
    fig.suptitle("MIC distributions: where isolates sit on the concentration scale",
                 x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.text(0.01, 0.005, SOURCE_NOTE, fontsize=7.5, color="#6B7780")
    fig.tight_layout(rect=(0, 0.09, 1, 0.94))
    path = OUT_DIR / "fig2_mic_distribution.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def fig3_multidrug_resistance(mdr: pd.DataFrame) -> Path:
    dist = mdr["categories_R"].value_counts().sort_index()
    dist = dist.reindex(range(0, int(dist.index.max()) + 1), fill_value=0)
    n = len(mdr)
    n_mdr = int(mdr["MDR"].sum())
    fig, ax = plt.subplots(figsize=(8.5, 5.2))
    colors = [COL_R if k >= 3 else "#7C8B99" for k in dist.index]
    bars = ax.bar(dist.index, dist.values, color=colors, width=0.72, zorder=3)
    for b, v in zip(bars, dist.values):
        if v > 0:
            ax.text(b.get_x() + b.get_width() / 2, v + 0.3, str(int(v)), ha="center",
                    fontsize=10, fontweight="bold")
    ax.axvline(2.5, color=COL_R, linestyle="--", linewidth=1)
    ymax = max(dist.values) + 3
    ax.set_ylim(0, ymax)
    ax.text(-0.35, ymax * 0.86, "Dashed line: MDR threshold\n(resistant to 3 or more categories)", color=COL_R, fontsize=9.5, va="top")
    ax.set_xticks(list(dist.index))
    ax.set_xlabel("Number of antibiotic categories the isolate is resistant to")
    ax.set_ylabel("Number of isolates")
    ax.set_title("Multidrug resistance (MDR) among E. coli isolates", loc="left", pad=24)
    ax.text(0, 1.015, f"{n_mdr} of {n} isolates ({100 * n_mdr / n:.0f}%) are multidrug-resistant",
            transform=ax.transAxes, fontsize=10.5, color="#5B6872")
    ax.legend(handles=[Patch(color="#7C8B99", label="Not MDR (0-2 categories)"),
                       Patch(color=COL_R, label="MDR (3 or more categories)")],
              frameon=False, loc="upper right")
    ax.grid(axis="y", color="#E3E8EC", zorder=0)
    ax.set_axisbelow(True)
    fig.text(0.01, 0.005, "Data: 61 E. coli isolates, rabbit farms, Sichuan, China (Hu et al. 2025, doi:10.3389/fcimb.2025.1663852), via BV-BRC.\n"
             "MDR = resistant to at least one agent in 3 or more antimicrobial categories (Magiorakos et al. 2012).",
             fontsize=7.5, color="#6B7780")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    path = OUT_DIR / "fig3_multidrug_resistance.png"
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


# ---------------------------------------------------------------------------
# 5. Main
# ---------------------------------------------------------------------------
def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    df = load_data()
    n_isolates = df["isolate"].nunique()

    print("=" * 64)
    print("E. coli antibiotic resistance mini-project")
    print("=" * 64)
    print(f"Rows (isolate x antibiotic tests): {len(df)}")
    print(f"Isolates: {n_isolates}    Antibiotics: {df['antibiotic'].nunique()}")
    print("\nOverall interpretation counts:")
    print(df["interpretation"].value_counts().reindex(["S", "I", "R"]).to_string())

    tab = resistance_table(df)
    print("\nResistance by antibiotic (sorted by % resistant):")
    print(tab[["antibiotic", "n_tested", "S", "I", "R", "percent_R"]].to_string(index=False))
    tab.to_csv(OUT_DIR / "summary_resistance_by_antibiotic.csv", index=False)

    mdr = mdr_table(df)
    n_mdr = int(mdr["MDR"].sum())
    print(f"\nMDR isolates (R to >= 3 antibiotic categories): {n_mdr} of {n_isolates} "
          f"({100 * n_mdr / n_isolates:.1f}%)")
    print("Distribution of 'categories resistant':")
    print(mdr["categories_R"].value_counts().sort_index().to_string())
    mdr.to_csv(OUT_DIR / "summary_mdr_by_isolate.csv", index=False)

    paths = [
        fig1_resistance_by_antibiotic(tab, n_isolates),
        fig2_mic_distribution(df),
        fig3_multidrug_resistance(mdr),
    ]
    print("\nSaved tables and charts in:", OUT_DIR)
    for p in paths:
        print("  -", p.name)
    print("Done.")


if __name__ == "__main__":
    main()
