# Source Code

This directory contains the reusable Python modules used by the Customer Churn Prediction & Retention Analytics project.

## Modules

### `preprocessing.py`

Contains data-preparation utilities used to:

- Load and validate customer data
- Prepare the churn target
- Separate features and target
- Encode categorical variables
- Scale numerical variables
- Build the preprocessing pipeline

### `modeling.py`

Contains machine-learning model training and optimization functionality.

Models evaluated include:

- Logistic Regression
- Decision Tree
- Random Forest
- Gradient Boosting

It also contains the optimized Gradient Boosting training workflow and hyperparameter configuration.

### `prediction.py`

Contains the prediction layer used to:

- Generate customer churn predictions
- Calculate churn probability
- Assign customer risk segments
- Support the deployed Streamlit application

## Risk Segmentation

Predicted churn probabilities are converted into three business-oriented segments:

| Segment | Probability Range |
|---|---:|
| Low Risk | `< 30%` |
| Medium Risk | `30% – 60%` |
| High Risk | `> 60%` |

## Design

The source code is separated into independent modules so that preprocessing, modeling, and prediction logic can be reused by both the analysis notebook and deployment application.