# Data dictionary

Dataset: *Medicinpriser* from [Sundhedsdatabank](https://sundhedsdatabank.dk/medicin/medicinpriser-menu), published 28 September 2026. 135 pricing periods of 14 days, from 9 August 2021 to 28 September 2026.

Unit of observation after preparation (Notebook 02): one product (`Product_ID`) at one prediction date (`Date`). The target refers to the next pricing period (`Target_Date` = `Date` + 14 days).

## Source columns

| Column (original) | Name used | Description | Used as |
|---|---|---|---|
| ATC | `ATC` | ATC code (therapeutic classification) | First letter → `ATC_Group` |
| Lægemiddel | `Drug_Name` | Trade name | Product type classification |
| Indholdsstof | `Active_Ingredient` | Active substance | Comparison group |
| Varenummer | `Product_ID` | Product (package) number, string with leading zeros | Identifier |
| Pakning | `Package_Size` | Package size | Comparison group |
| Styrke | `Strength` | Strength | Comparison group |
| Form | `Dosage_Form` | Dosage form | Comparison group |
| Firma | `Company` | Company selling the product | Competition features, product type |
| Indikator | `Indicator` | AIP, AUP, DDD or AUP_pr_DDD | Only **AUP** rows are used |
| 20210809 … 20260928 | `AUP` per `Date` | Price per period | Price history and target |

**AUP vs AIP.** AIP is the pharmacy purchase price; AUP is the pharmacy retail price, derived from AIP through regulated mark-ups, fees and VAT. We use AUP because it determines which package is the cheapest in a substitution group. AIP for the target period is never used (it would reveal the target).

## Targets

| Variable | Definition | Available at prediction time? |
|---|---|---|
| `Future_AUP` | The **actually observed** AUP of the same product in the next period (`shift(-1)` per product). Not an estimate. | No – target, used for evaluation (DKK) |
| `Log_Change` | `log(Future_AUP / AUP)`; 0 = unchanged price | No – target the models learn |

## Features (all known at the prediction date)

| Feature | Definition |
|---|---|
| `Log_AUP` | log of current AUP |
| `1_period` | `log(AUP_t / AUP_{t-1})`; 0 if the earlier price is missing |
| `2_period` | `log(AUP_t / AUP_{t-2})`; 0 if the earlier price is missing |
| `3_months` | `log(AUP_t / AUP_{t-6})`; 6 pricing periods (84 days, about 3 months); 0 if the earlier price is missing |
| `1_year` | `log(AUP_t / AUP_{t-26})`; 26 pricing periods (364 days, about 1 year); 0 if the earlier price is missing |
| `Volatility_6` | Std. of 1-period log returns over the last 6 periods |
| `Changes_Last_6` | Number of price changes in the last 6 periods |
| `Periods_Observed` | Number of periods with a recorded price so far (product age) |
| `Periods_Since_Change` | Periods since the price last changed |
| `Has_Previous_AUP` | 1 if the price in the previous period exists (filter for established products) |
| `Number_of_Companies`, `Number_of_Products` | Competitors in the comparison group in the current period |
| `Parallel_Imports_in_Group` | Number of parallel-imported products in the group |
| `Rel_To_Lowest`, `Rel_To_Median` | log of AUP relative to the group's lowest / median AUP |
| `Price_Rank`, `Is_Cheapest` | Rank in the group (1 = cheapest) and cheapest indicator |
| `Was_Cheapest_Prev` | Cheapest in the group in the previous period |
| `Lowest_Change_1` | log change of the group's lowest price since the previous period |
| `Companies_Change_1` | Change in number of companies since the previous period |
| `Product_Type` | Original / Parallel import / Generic (heuristic, Notebook 01 Section 8) |
| `ATC_Group` | First level of the ATC code |
| `Target_Month` | Month of the target period |

Comparison group = active ingredient + strength + package size + dosage form. These approximate, but are not identical to, the official substitution groups.

## Leakage safeguards

- Chronological split on `Target_Date`: train 2021–2024, validation 2025, test 2026.
- All history features are computed with backward shifts and checked against direct date look-ups (Notebook 02, Section 9.1).
- Missing history values are filled with fixed neutral values (no learned parameters).
- Scaling is fitted inside the model pipelines on training data only. Dummy columns are constructed outside the pipelines using categories fixed from the training data (development data for the final refit).

## Decision evaluation population

- **Established candidates:** products present in the fitted model's training/development dataset and with an observed AUP in the previous period (`Has_Previous_AUP = 1`). The main evaluation also requires an observed `Future_AUP`.
- **Eligible group-period:** a comparison group and `Target_Date` with at least two companies among those candidates. Correct Product compares the selected candidate's realised price with the minimum realised price in this same subset, using a 0.01 DKK tolerance.
- **Observed-price sensitivity:** keep the selected candidates and eligible group-periods fixed, but compare their realised prices with all observed `Future_AUP` values in `aup_val.csv` or `aup_test.csv`. These files still require a known current price and complete grouping information. The check does not evaluate a new choice policy or include unobserved future prices or products absent at the current date.
- **Missing-label coverage:** count established candidates in the separately saved missing-future files and the evaluated group-periods they touch. These counts do not establish the size or direction of selection bias.
- **Loss warning:** for a uniquely cheapest current candidate, predict a loss only when its predicted price is more than 0.01 DKK above the lowest predicted price among eligible candidates. A different selected product ID at a tied price is not a loss.

Hyperparameter tuning uses MAE of `Log_Change`, while final model selection uses Correct Product on 2025. Retrospective year checks reuse settings selected on 2025. The 2026 evaluation corrections and sensitivity checks were made after inspecting the initial holdout results; the holdout was not used to change features, model families or hyperparameter grids.
