"""Streamlit deployment for Customer Churn Prediction."""

from pathlib import Path
import sys

import streamlit as st


# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from src.modeling import train_optimized_model
from src.prediction import predict_customer, risk_segment


# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide",
)


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

st.title("📊 Customer Churn Prediction")
st.markdown(
    "Predict customer churn probability and identify retention risk."
)

st.divider()


# ---------------------------------------------------------
# Load Model
# ---------------------------------------------------------

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "customer_churn.csv"


@st.cache_resource
def load_model():
    """Train and cache the optimized Gradient Boosting pipeline."""
    pipeline, _, _ = train_optimized_model(DATA_PATH)
    return pipeline


pipeline = load_model()


# ---------------------------------------------------------
# Customer Input
# ---------------------------------------------------------

st.subheader("Customer Information")

col1, col2 = st.columns(2)

with col1:
    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=100,
        value=12,
    )

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0,
        step=1.0,
    )

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=840.0,
        step=10.0,
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        options=[0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No",
    )

with col2:
    contract = st.selectbox(
        "Contract",
        options=[
            "Month-to-month",
            "One year",
            "Two year",
        ],
    )

    payment_method = st.selectbox(
        "Payment Method",
        options=[
            "Bank Transfer",
            "Credit Card",
            "Electronic Check",
        ],
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        options=[
            "Yes",
            "No",
        ],
    )


# ---------------------------------------------------------
# Prediction
# ---------------------------------------------------------

st.divider()

if st.button(
    "Predict Churn Risk",
    type="primary",
    use_container_width=True,
):

    customer = {
        "Tenure": tenure,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges,
        "SeniorCitizen": senior_citizen,
        "Contract": contract,
        "PaymentMethod": payment_method,
        "PaperlessBilling": paperless_billing,
    }

    result = predict_customer(
        pipeline,
        customer,
    )

    probability = result["churn_probability"]
    prediction = result["prediction"]
    segment = risk_segment(probability)

    st.subheader("Prediction Result")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Predicted Status",
            prediction,
        )

    with col2:
        st.metric(
            "Churn Probability",
            f"{probability:.1%}",
        )

    with col3:
        st.metric(
            "Risk Segment",
            segment,
        )

    if segment == "Low Risk":
        st.success(
            "Low churn risk — customer is currently unlikely to churn."
        )

    elif segment == "Medium Risk":
        st.warning(
            "Medium churn risk — consider targeted retention actions."
        )

    else:
        st.error(
            "High churn risk — customer may require immediate retention attention."
        )


# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------

st.divider()

st.caption(
    "Customer Churn Prediction & Retention Analytics | "
    "Optimized Gradient Boosting"
)