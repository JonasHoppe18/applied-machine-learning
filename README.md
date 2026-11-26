# Applied Machine Learning — Group 7

CBS Applied Machine Learning group project (2026).

**Business question:** How can patients in Denmark avoid paying more than necessary for their medicine?

**ML question:** Can we predict the next 14-day pharmacy price (AUP) of each medicine package from its price history and the prices of comparable packages (same active ingredient, strength, package size and dosage form), so that we point to the package that will be cheapest more often than by assuming prices stay the same?

**Use case:** A patient who takes the same medicine regularly can often choose between several packages with the same active ingredient, strength, package size and dosage form. Before the next pricing period, the model points to the package expected to be cheapest. The patient can then ask the pharmacy for that package.

**What success looks like:** The model finds the cheapest package more often than the persistence baseline (unchanged prices), and the patient pays less on average when following it.

The study covers package prices before personal reimbursement and uses groups based on product details. Notebook 04 explains what this means for patient use.

## Data

The source is the [Sundhedsdatabank Medicinpriser dataset](https://sundhedsdatabank.dk/medicin/medicinpriser-menu), published on 28 September 2026. Save the CSV as `data/raw/medicinpriser-udgivet-28092026.xlsx - Medicinpriser data.csv`. Git excludes raw and processed data.

See the [data dictionary](docs/data_dictionary.md) for columns, model inputs and evaluation terms.

## Setup

From the project folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`. The package versions used for the verified run are in `requirements-lock.txt`. Python and platform details are in `reports/run_environment.json`.

## Run the notebooks

Run them in this order with a fresh kernel for each. Use `notebooks/` as the working folder.

1. [Data exploration](notebooks/01_data_exploration_and_cleaning.ipynb) checks missing prices, defines comparison groups and estimates product types.
2. [Data preparation](notebooks/02_data_preparation.ipynb) builds inputs from price histories and splits the data by the date of the price to predict.
3. [Model training](notebooks/03_model_training.ipynb) tunes models with time-based folds inside 2021–2024, compares them with unchanged prices on 2025 and saves the selected model.
4. [Final evaluation](notebooks/04_final_model_evaluation.ipynb) refits the selected model using 2021–2025 and checks price accuracy and cheapest-product choices on 2026.

All analysis code is in the notebooks. Generated data and the selected model go in `data/processed/`. Figures go in `reports/figures/` and result tables in `reports/tables/`.

## Collaboration

Use a separate branch and open a pull request to `main` for review. Keep raw and processed data out of commits.

**Group 7:** Katrine Minna Stokkendal Thomsen, Philip Jørgen Maurice Bøgh, Oliver Hemmingsen & Jonas Hoppe.
