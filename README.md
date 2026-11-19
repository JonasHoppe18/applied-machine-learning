# Applied Machine Learning — Group 7

CBS Applied Machine Learning group project (2026).

## Research objective
**Research question:** How accurately can machine learning predict the pharmacy retail price (AUP) of Danish pharmaceutical products one 14-day pricing period ahead, and does this improve the identification of the cheapest established product with an observed next-period price within a comparison group compared with assuming unchanged prices?

**Use case:** Danish pharmacies must dispense the cheapest package in a substitution group, and prices change every 14 days. A pricing analyst at a generic or parallel-import company sets next period's price without knowing competitors' next prices. The model predicts next period's AUP for all products in a comparison group, and thereby which product will be the cheapest.

**Target:** `Future_AUP`, the observed AUP of the same product in the next period (not an estimate). Models learn the relative change `log(Future_AUP / AUP)`. We use AUP rather than AIP (as in the proposal) because AUP determines which package is the cheapest.

Products are assigned estimated types (original, parallel import or generic) using company and drug-name rules (Notebook 01, Section 8). This heuristic classification is used to construct model features; the types are not verified product classifications.

## Dataset
Source: [Sundhedsdatabank — Medicinpriser](https://sundhedsdatabank.dk/medicin/medicinpriser-menu).

Download the public dataset and put the CSV in `data/raw/`. The original and processed datasets stay local and are excluded from Git; document the exact publication date. The analysis uses the version published 28 September 2026. See `docs/data_dictionary.md` for definitions.

## Structure
- `data/raw/`: downloaded source data (ignored by Git)
- `data/processed/`: generated modelling data (ignored by Git)
- `notebooks/`: analyses and experiments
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

`requirements-lock.txt` records the exact package versions from the verified run. Use `python -m pip install -r requirements-lock.txt` to recreate that package set; Python and platform details are recorded in `reports/run_environment.json`. The lock file is a snapshot of that environment, not a guarantee of compatibility with every Python version or platform.

## Notebooks (run in order)
1. `01_data_exploration_and_cleaning.ipynb` – data quality, comparison groups, parallel import and product types. Exports `aup_wide.csv` and `product_types.csv`.
2. `02_data_preparation.ipynb` – target, features known at the prediction date, chronological split, integrity checks. Exports train/val/test files.
3. `03_model_training.ipynb` – two baselines and the regression models from the course, tuned with `GridSearchCV` on 2025; price and decision metrics, broader observed-price benchmark sensitivity, missing-label coverage, fitting graph, retrospective robustness over years, and feature importance. Runtime depends on the machine.
4. `04_final_model_evaluation.ipynb` – the selected model retrained on 2021–2025 and evaluated on the 2026 temporal holdout: price accuracy and residuals, cheapest-product decisions and benchmark sensitivity, price-based warnings with a 0.01 DKK tie tolerance, hypothetical expected value scenarios, error analysis, fairness assessment with `fairlearn`, and practical and ethical boundaries.

All code is in the notebooks. Figures are saved to `reports/figures/`.

## Modelling principles
1. Decision maker: pricing analyst; horizon: one 14-day pricing period.
2. Target: next-period **observed AUP**, using only features known at prediction time.
3. Chronological training (2021–2024), validation (2025) and test (2026) periods; no future-information leakage.
4. Compare the persistence baseline (unchanged price) against multiple regression models.
5. Primary metric: Correct Product among established products with an observed next-period price, in group-periods with at least two eligible companies. Also MAE/RMSE, MAPE and regret. A sensitivity table keeps choices and group-periods fixed while comparing with all observed next-period prices in the prepared validation/test dataset; it does not evaluate a model selecting from the full market.
6. Hyperparameters are tuned using log-change MAE as a surrogate; the tuned models are selected using Correct Product. Retrospective 2023–2024 checks reuse settings selected on 2025 and are not independent historical forecasts.
7. Missing-label row counts and affected group-period counts describe coverage, not the size of selection bias. Expected value uses hypothetical margins, costs and intervention success; it is not measured profit.

## Evaluation review

The 2026 results had already been inspected before correcting the warning rule for predicted price ties and adding the benchmark and coverage checks. No features, model families, hyperparameter grids or model-selection criteria were changed in this review. The rerun evaluates the same holdout; it does not create a new independent test set. Notebook outputs, figures and summaries should always be regenerated together after an evaluation change.

## Collaboration
Create a separate branch for each task and open a pull request into `main`. Ask a teammate to review before merging. Avoid committing raw data or large notebook outputs.

**Group 7:** Katrine Minna Stokkendal Thomsen, Philip Jørgen Maurice Bøgh, Oliver Hemmingsen & Jonas Hoppe.
