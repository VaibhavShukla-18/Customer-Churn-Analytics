# Deployment

This directory contains the deployment resources for the Customer Churn Prediction & Retention Analytics project.

## Purpose

The deployment component provides a simple interface for generating customer churn predictions using the trained Gradient Boosting model.

## Model

The deployment uses the optimized Gradient Boosting Classifier with:

- Learning Rate: `0.1`
- Maximum Depth: `4`
- Minimum Samples Leaf: `2`
- Minimum Samples Split: `10`
- Estimators: `100`

## Prediction Output

For an individual customer, the application provides:

- Predicted customer status
- Churn probability
- Churn risk segment

### Risk Segments

| Churn Probability | Risk Segment |
|---|---|
| < 30% | Low Risk |
| 30%–60% | Medium Risk |
| > 60% | High Risk |

## Running the Deployment

From the project root:

```bash
streamlit run deployment/app.py