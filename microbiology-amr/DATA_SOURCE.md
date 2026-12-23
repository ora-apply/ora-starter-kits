# Data source and license

## Dataset

**E. coli antimicrobial susceptibility (MIC + S/I/R interpretation), 61 isolates, 17 antibiotics.**

- **Original study:** Hu Z, Chen D, Shi T, Huang Y, Cui X, Li X, et al. *Antimicrobial resistance of Enterobacteriaceae in rabbit farms: an underestimated reservoir harboring mcr-1.1.* Frontiers in Cellular and Infection Microbiology, 2025. DOI: [10.3389/fcimb.2025.1663852](https://doi.org/10.3389/fcimb.2025.1663852) - PubMed ID [41104134](https://pubmed.ncbi.nlm.nih.gov/41104134/). The article is open access under **CC BY**.
- **Where the numbers were downloaded from:** BV-BRC (Bacterial and Viral Bioinformatics Resource Center), public database, https://www.bv-brc.org . BV-BRC states: *"All public data in BV-BRC is freely available without restriction on its use."* (https://www.bv-brc.org/docs/system_documentation/data_management_sharing.html)
- **Downloaded:** 23 December 2026, through the public BV-BRC API:
  - AMR records: `https://www.bv-brc.org/api/genome_amr/?and(eq(taxon_id,562),eq(pmid,41104134))&limit(5000)` (Accept: text/csv) -> 1,037 records
  - Genome metadata (strain name, BioSample, collection year, host, isolation source): `https://www.bv-brc.org/api/genome/?in(genome_id,(...))` -> 61 genomes
- All records are **laboratory MIC tests** interpreted with **CLSI M100 (33rd edition)**.

No values were invented or changed. Only column names were simplified, isolate names were taken from the BV-BRC strain field, and S/I/R words were shortened to S, I and R.

## Files

| File | Content |
|---|---|
| `data/raw/bvbrc_genome_amr_pmid41104134_raw.csv` | Raw AMR download (21 original BV-BRC columns) |
| `data/raw/bvbrc_genome_metadata_pmid41104134_raw.csv` | Raw genome metadata download |
| `data/ecoli_amr_mic.csv` | Tidy table used by the scripts |

### Columns in `data/ecoli_amr_mic.csv`

| Column | Meaning |
|---|---|
| `isolate` | Isolate / strain name (e.g. A1, C16, RX50) |
| `genome_id` | BV-BRC genome ID |
| `biosample` | NCBI BioSample accession |
| `antibiotic` | Antibiotic tested |
| `mic_mg_L` | MIC as reported, in mg/L. `<=0.25` means "at or below 0.25" (lowest tested), `>32` means "above 32" (highest tested). For drug combinations the two numbers are the two drugs, e.g. `8/152`. |
| `interpretation` | S = susceptible, I = intermediate, R = resistant (as reported by the study, CLSI) |
| `testing_standard` | CLSI M100-33rd |
| `collection_year` | Year of collection (2023 or 2024) |
| `host`, `isolation_source` | As recorded in BV-BRC metadata ("not reported" when empty). Note: a few metadata entries look inconsistent in the source (e.g. one isolation source text mentions a Panama wastewater plant while the location is Sichuan, China). These columns are **not** used in the charts. |

## How to cite (for a portfolio or report)

> Data: Hu et al. (2025), Front. Cell. Infect. Microbiol., doi:10.3389/fcimb.2025.1663852, accessed through BV-BRC (https://www.bv-brc.org).

## MDR definition used

Magiorakos AP et al. (2012) *Multidrug-resistant, extensively drug-resistant and pandrug-resistant bacteria.* Clin Microbiol Infect 18:268-281. MDR = acquired non-susceptibility to at least one agent in three or more antimicrobial categories. Here we count an isolate as MDR if it is **R** to at least one antibiotic in 3 or more categories (intermediate results are not counted). The antibiotic-to-category mapping is written at the top of each script, so you can check or change it.
