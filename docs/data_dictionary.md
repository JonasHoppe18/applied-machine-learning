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

AUP is the pharmacy retail price. AIP is the pharmacy purchase price. The model uses AUP histories.

41 gene-therapy packages (mostly Zolgensma) are listed at 9,999,989.95 DKK in every period they appear. This looks like a ceiling in the price list rather than a market price. They stay in the data; Notebook 04 reports DKK errors with and without them.

## What the model predicts

| Variable | Meaning |
|---|---|
| `Future_AUP` | The recorded AUP for the same package in the following 14-day period. We use it to score predictions in DKK. |
| `Log_Change` | The change the model learns: `log(Future_AUP / AUP)`. Zero means the price stayed the same. |

## Model inputs

| Feature | Definition |
|---|---|
| `Log_AUP` | log of current AUP |
| `1_period` | `log(AUP_t / AUP_{t-1})`; 0 if the earlier price is missing |
| `2_period` | `log(AUP_t / AUP_{t-2})`; 0 if the earlier price is missing |
| `3_months` | `log(AUP_t / AUP_{t-6})`; 6 pricing periods (84 days, about 3 months); 0 if the earlier price is missing |
| `1_year` | `log(AUP_t / AUP_{t-26})`; 26 pricing periods (364 days, about 1 year); 0 if the earlier price is missing |
| `Volatility_6` | How much one-period log price changes vary over the last six periods (standard deviation) |
| `Changes_Last_6` | Number of price changes in the last 6 periods |
| `Periods_Observed` | Number of periods with a recorded price so far (length of the recorded history) |
| `Periods_Since_Change` | Periods since the price last changed |
| `Has_Previous_AUP` | 1 if the price in the previous period exists (filter for established products) |
| `Has_1_year` | 1 if the price 26 periods earlier exists, so a filled zero in `1_year` can be told apart from a real zero change |
| `Number_of_Companies`, `Number_of_Products` | Number of distinct company names and product IDs in the comparison group in the current period |
| `Parallel_Imports_in_Group` | Number of products estimated as parallel imports in the group |
| `Rel_To_Lowest`, `Rel_To_Median` | Log of current AUP divided by the group minimum or median |
| `Price_Rank`, `Is_Cheapest` | Rank in the group (1 = cheapest) and cheapest indicator |
| `Was_Cheapest_Prev` | Cheapest in the group in the previous period |
| `Lowest_Change_1` | log change of the group's lowest price since the previous period |
| `Companies_Change_1` | Change in number of companies since the previous period |
| `Product_Type` | Estimated type: Original, Parallel import or Generic (Notebook 01, Section 5) |
| `ATC_Group` | First character of the ATC code, representing a broad therapeutic group |
| `Target_Month` | Month of the target period |

## Evaluation terms

| Term | Meaning |
|---|---|
| Comparison group | Packages with the same active ingredient, strength, package size and dosage form. |
| Established candidate | A product seen in training (or in the development data for the final model) with a recorded price in the previous period. Scoring also requires the recorded next price. |
| Group-period | One comparison group in one 14-day period. We score cheapest-product choices when at least two company names are represented among the eligible candidates. |
| Correct Product | The chosen product's actual next price is within 0.01 DKK of the cheapest eligible price. If predictions tie, we sort by company and product number to pick consistently. |
| Regret | The chosen package's actual next price minus the cheapest eligible price, in DKK. |
| Wider benchmark | We keep the same choices and group-periods, then compare each choice with the cheapest recorded next price in the prepared test data. Those rows have a current price and complete group details. |
| Missing next prices | We count established candidates without a recorded next price and how many evaluated group-periods they affect. |

## Checks on timing

Notebook 02 checks targets and historical inputs against the source dates. We keep gaps in the time series so each lag covers the intended number of 14-day periods. Fixed fill values apply to missing inputs. Current and target prices require observations. We learn category values and scaling from training data. Hyperparameters are tuned with two time-based folds inside 2021–2024 (validate on 2023, then on 2024); 2025 is used once, to select a model; 2021–2025 is used for the final refit, which is tested once on 2026.
