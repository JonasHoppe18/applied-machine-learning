# Applied Machine Learning — Group 7

CBS Applied Machine Learning group project (2026).

## Research objective
**Proposed question:** How accurately can machine-learning models predict Danish pharmaceutical pharmacy purchase prices (AIP) one pricing period ahead, using only information available at the time of prediction?

We will compare a simple last-price baseline with several regression models. Parallel import is relevant industry context, but its effect on prices cannot be established without identifying parallel-imported products and an appropriate research design.

## Dataset
Source: [Sundhedsdatabank — Medicinpriser](https://sundhedsdatabank.dk/medicin/medicinpriser-menu).

Download the public dataset and put the CSV in `data/raw/`. The original and processed datasets stay local and are excluded from Git; document the exact publication date. Validate the meaning of AIP, price indicators, price periods, product IDs and missing data before modelling.

## Structure
- `data/raw/`: downloaded source data (ignored by Git)
- `data/processed/`: generated modelling data (ignored by Git)
- `notebooks/`: analyses and experiments
- `src/`: reusable Python code
- `docs/data_dictionary.md`: definitions and leakage checks
- `reports/figures/`: report graphics

## Setup
```bash
git clone https://github.com/JonasHoppe18/applied-machine-learning.git
cd applied-machine-learning
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```
On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

## Modelling principles
1. Define the decision maker and prediction horizon (one future price period).
2. Construct next-period **observed AIP** as the target, using only features known at prediction time.
3. Inspect missingness and products entering or leaving the market.
4. Use chronological training, validation and holdout test periods; avoid future-information leakage.
5. Compare the last-known-price baseline against multiple regression approaches.
6. Report MAE/RMSE and interpret errors, limitations, and practical value.

## Collaboration
Create a separate branch for each task and open a pull request into `main`. Ask a teammate to review before merging. Avoid committing raw data or large notebook outputs.

**Group 7:** Katrine Minna Stokkendal Thomsen, Philip Jørgen Maurice Bøgh, Oliver Hemmingsen & Jonas Hoppe.

Document any AI assistance in line with CBS rules and make sure everyone can explain the submitted work.
