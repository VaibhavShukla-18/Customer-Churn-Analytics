"""Preprocessing utilities for Customer Churn Analytics."""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


NUMERICAL_FEATURES = [
    "Tenure",
    "MonthlyCharges",
    "TotalCharges",
    "SeniorCitizen",
]

CATEGORICAL_FEATURES = [
    "Contract",
    "PaymentMethod",
    "PaperlessBilling",
]


def build_preprocessor():
    """Create the preprocessing pipeline used by the churn models."""
    return ColumnTransformer(
        transformers=[
            (
                "num",
                StandardScaler(),
                NUMERICAL_FEATURES,
            ),
            (
                "cat",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False,
                ),
                CATEGORICAL_FEATURES,
            ),
        ],
        remainder="drop",
    )


def prepare_target(df: pd.DataFrame) -> pd.Series:
    """Return a binary churn target from common Churn encodings."""

    target = df["Churn"]

    if target.dtype == object:
        mapping = {
            "Yes": 1,
            "No": 0,
            "Churned": 1,
            "Stayed": 0,
        }
        target = target.map(mapping)

    return pd.to_numeric(target, errors="raise").astype(int)