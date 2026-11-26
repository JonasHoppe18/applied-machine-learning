# Evaluation functions shared by notebook 03 (validation) and notebook 04 (test).
# Keeping them in one file makes sure both notebooks score the models in exactly the same way.

import numpy as np
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_absolute_percentage_error
from sklearn.metrics import root_mean_squared_error

# a comparison group: same active ingredient, strength, package size and form in the same pricing period
group_columns = ["Active_Ingredient", "Strength", "Package_Size", "Dosage_Form", "Target_Date"]


# price errors: compare predicted and observed next-period package prices
def get_metrics(model_name, predicted_price, data):
    actual = data["Future_AUP"]
    predicted_price = np.asarray(predicted_price)
    changed = (actual != data["AUP"]).to_numpy()
    if changed.any():
        mape_changed = mean_absolute_percentage_error(actual[changed], predicted_price[changed]) * 100
    else:
        mape_changed = np.nan
    return {
        "Model": model_name,
        "MAE (DKK)": mean_absolute_error(actual, predicted_price),
        "MAPE (%)": mean_absolute_percentage_error(actual, predicted_price) * 100,
        "RMSE (DKK)": root_mean_squared_error(actual, predicted_price),
        "MAPE changed prices (%)": mape_changed,
    }


# cheapest product: in each group-period with at least two companies, pick the lowest predicted price
# regret is the package-price difference to the actual cheapest package (not the patient's copayment)
def cheapest_product_metrics(model_name, predicted_price, data):
    df = data[group_columns + ["Company", "Product_ID", "Future_AUP"]].copy()
    df["Predicted"] = predicted_price
    df = df[df.groupby(group_columns)["Company"].transform("nunique") >= 2]
    df["Lowest_Future_AUP"] = df.groupby(group_columns)["Future_AUP"].transform("min")

    # sort first, so equal predicted prices are resolved the same way for all models
    df = df.sort_values(group_columns + ["Company", "Product_ID"])
    chosen = df.loc[df.groupby(group_columns)["Predicted"].idxmin()].copy()

    regret = chosen["Future_AUP"] - chosen["Lowest_Future_AUP"]
    chosen["Correct"] = regret <= 0.01
    metrics = {
        "Model": model_name,
        "Group-periods": len(chosen),
        "Correct Product (%)": chosen["Correct"].mean() * 100,
        "Mean Regret (DKK)": regret.mean(),
    }
    return metrics, chosen
