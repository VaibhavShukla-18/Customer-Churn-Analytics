# Visualizations

This directory contains the key visualizations generated during the Customer Churn Prediction & Retention Analytics project.

The visualizations cover exploratory data analysis, feature relationships, model evaluation, optimization, customer risk segmentation, and retention prioritization.

---

## Visualization Catalog

| # | Visualization | Purpose |
|---|---|---|
| 01 | `01_tenure_distribution.png` | Distribution of customer tenure |
| 02 | `02_monthly_charges_boxplot.png` | Monthly charge distribution and outliers |
| 03 | `03_total_charges_violin.png` | Distribution of total customer charges |
| 04 | `04_contract_distribution.png` | Customer distribution across contract types |
| 05 | `05_payment_method_distribution.png` | Distribution of customer payment methods |
| 06 | `06_churn_distribution.png` | Overall churn vs. retention distribution |
| 07 | `07_churn_by_contract.png` | Churn behavior across contract types |
| 08 | `08_monthly_vs_total_charges.png` | Relationship between monthly and total charges |
| 09 | `09_tenure_by_churn.png` | Tenure differences between churned and retained customers |
| 10 | `10_correlation_heatmap.png` | Correlation analysis among numerical variables |
| 11 | `11_logistic_confusion_matrix.png` | Logistic Regression classification performance |
| 12 | `12_decision_tree_structure.png` | Decision Tree model structure |
| 13 | `13_random_forest_feature_importance.png` | Feature importance from Random Forest |
| 14 | `14_comparative_roc_curve.png` | ROC curve comparison across ML models |
| 15 | `15_gradient_boosting_optimization_comparison.png` | Baseline vs. optimized Gradient Boosting |
| 16 | `16_customer_churn_risk_distribution.png` | Distribution of predicted customer churn-risk segments |
| 17 | `17_retention_priority_matrix.png` | Retention priorities by contract type and churn risk |

---

## Key Analytical Visuals

### Model Evaluation

The project includes multiple model-evaluation visuals:

- Logistic Regression confusion matrix
- Decision Tree structure
- Random Forest feature importance
- Comparative ROC curve
- Gradient Boosting optimization comparison

### Customer Risk Analysis

The final business-focused visualizations include:

- Customer churn risk distribution
- Contract type × churn risk retention matrix

These translate machine-learning predictions into actionable customer-retention insights.

---

## Key Findings Visualized

The visualizations highlight several important patterns:

- Month-to-month customers show substantially higher churn risk than customers on longer-term contracts.
- Tenure is an important predictor of customer churn.
- Customer charges provide additional predictive information.
- Gradient Boosting provides strong baseline performance and improves further after hyperparameter optimization.
- The optimized model achieves **98.00% accuracy**, **100.00% precision**, **81.82% recall**, **0.9000 F1-score**, and **1.0000 ROC-AUC** on the test set.
- **51 customers (10.2%)** are classified as high risk.
- High-risk month-to-month customers form the most important immediate retention segment.

---

## Visualization Naming Convention

All files follow a numbered naming convention:

```text
01_...
02_...
03_...
...
17_...