# Presentation Notes

## Slide 1 — Customer Churn Prediction & Retention Analytics
Introduce the project as an end-to-end machine-learning solution focused on churn prediction and retention prioritization.

## Slide 2 — Business Problem & Objective
Explain why churn matters and that the project moves from analysis to actionable retention decisions.

## Slide 3 — Dataset Overview
Mention the 500 customer records, seven modeling predictors, and the preprocessing pipeline that produced 12 processed features.

## Slide 4 — Exploratory Findings
Month-to-month customers have the highest observed churn rate at 20.6%, compared with 6.9% for two-year and 4.3% for one-year contracts. Tenure is the strongest feature in the Random Forest importance analysis.

## Slide 5 — Model Comparison
Four classifiers were evaluated. Gradient Boosting had the strongest baseline balance, with 97% accuracy and 0.8421 F1-score.

## Slide 6 — Optimization
Explain the 108-candidate, 5-fold search and selected parameters. Best cross-validation F1-score was 0.8693.

## Slide 7 — Optimized Performance
Emphasize recall improvement from 72.73% to 81.82% and F1 improvement from 0.8421 to 0.9000 while precision remained 100%.

## Slide 8 — Risk Segmentation
Model probabilities are converted into Low, Medium, and High risk tiers. There are 51 high-risk customers.

## Slide 9 — Retention Priority
The month-to-month group is the key business priority: 35 of its 170 customers are high risk, or 20.6%.

## Slide 10 — Recommendations
Focus on targeted retention, probability-based prioritization, personalization, and ongoing model monitoring.

## Slide 11 — Final Takeaway
Close by connecting model performance to business value: accurate prediction is useful because it enables focused retention action.
