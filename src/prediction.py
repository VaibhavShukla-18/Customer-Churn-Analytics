"""Customer-level churn prediction utilities."""

import pandas as pd


def predict_customer(pipeline, customer_data):
    """Return predicted churn status and churn probability."""

    if isinstance(customer_data, dict):
        customer_data = pd.DataFrame([customer_data])

    probability = float(
        pipeline.predict_proba(customer_data)[0, 1]
    )

    prediction = int(
        pipeline.predict(customer_data)[0]
    )

    return {
        "prediction": "Churned" if prediction == 1 else "Stayed",
        "churn_probability": probability,
    }


def risk_segment(probability):
    """Convert churn probability into business risk categories."""

    if probability < 0.30:
        return "Low Risk"

    if probability <= 0.60:
        return "Medium Risk"

    return "High Risk"