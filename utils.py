"""
Streamlit Churn Console Backend Utilities.
Provides mathematical operations for data preprocessing, scaling, and feature-vector assembly.
"""

import pandas as pd

def build_feature_dataframe(
    *,
    feature_names,
    credit_score: float,
    age: float,
    tenure: float,
    balance: float,
    num_products: float,
    estimated_salary: float,
    city: str,
    gender: str,
    has_cr_card: int,
    is_active_member: int,
) -> pd.DataFrame:
    """Assemble a single-row DataFrame in the exact column order the model expects."""
    row = {name: 0.0 for name in feature_names}

    row["CreditScore"] = float(credit_score)
    row["Age"] = float(age)
    row["Tenure"] = float(tenure)
    row["Balance"] = float(balance)
    row["NumOfProducts"] = float(num_products)
    row["EstimatedSalary"] = float(estimated_salary)

    city_col = f"City_{city}"
    if city_col in row:
        row[city_col] = 1.0

    row["Gender_Female"] = 1.0 if gender == "Female" else 0.0
    row["Gender_Male"] = 1.0 if gender == "Male" else 0.0

    row["HasCrCard_0"] = 1.0 if has_cr_card == 0 else 0.0
    row["HasCrCard_1"] = 1.0 if has_cr_card == 1 else 0.0

    row["IsActiveMember_0"] = 1.0 if is_active_member == 0 else 0.0
    row["IsActiveMember_1"] = 1.0 if is_active_member == 1 else 0.0

    return pd.DataFrame([row], columns=feature_names)


def scale_numeric_features(X: pd.DataFrame, scaler, scale_vars) -> pd.DataFrame:
    """Apply the persisted MinMaxScaler to the input DataFrame."""
    out = X.copy()
    ordered = [c for c in scale_vars if c in out.columns]
    out[ordered] = scaler.transform(out[ordered].astype(float))
    return out
