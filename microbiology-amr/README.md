# Microbiology / AMR Starter Kit

A small, beginner-friendly data project: read a **real public dataset** of *E. coli*
antibiotic susceptibility tests, compute summary statistics, and make 3 clean charts.
Runs on Windows (also Mac/Linux). Python version + optional R version.

## What's in this folder

| File | What it is |
|---|---|
| `data/ecoli_amr_mic.csv` | The tidy dataset used by the scripts (1,037 rows = 61 isolates x 17 antibiotics) |
| `data/raw/` | The original files exactly as downloaded from BV-BRC (for proof and re-checking) |
| `analyze_amr.py` | Python script (pandas + matplotlib) |
| `analyze_amr.R` | Optional R script (base R only, no extra packages) |
| `requirements.txt` | Python packages to install |
| `run_python.bat` | Windows: double-click to run the Python script |
| `output/` | Charts (PNG, 300 dpi) and summary tables (CSV) created by the scripts |
| `WINDOWS_SETUP_FA.md` | Step-by-step Windows setup guide in Farsi |
| `DATA_SOURCE.md` | Where the data comes from, license, and how it was prepared |

## Quick start (after installing Python, see WINDOWS_SETUP_FA.md)

```
pip install -r requirements.txt
python analyze_amr.py
```

## Results from the test run (23 Dec 2026)

- 61 isolates, 17 antibiotics, 1,037 tests: 655 S, 81 I, 301 R.
- Highest resistance: tetracycline 80.3%, ciprofloxacin 78.7%, nalidixic acid 75.4%, sulfamethoxazole/trimethoprim 68.9%, ampicillin 55.7%.
- No resistance found to meropenem, ertapenem or ceftazidime/avibactam (0%).
- Multidrug-resistant (resistant to 3 or more antibiotic categories, Magiorakos et al. 2012): **49 of 61 isolates (80.3%)**.
- Python and R give identical numbers.

## Charts

- `output/fig1_resistance_by_antibiotic.png` - S/I/R share for each antibiotic
- `output/fig2_mic_distribution.png` - MIC distributions for ciprofloxacin, tetracycline, ampicillin, meropenem
- `output/fig3_multidrug_resistance.png` - how many antibiotic categories each isolate resists (MDR)
- `output/R_fig*.png` - the same three charts made by the R script
