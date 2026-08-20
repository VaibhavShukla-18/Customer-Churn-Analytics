# Reports

This directory contains the documentation and analytical reports generated for the Customer Churn Prediction & Retention Analytics project.

## Project Report

The final project report will document the complete end-to-end workflow, including:

- Business problem and objectives
- Dataset description
- Exploratory Data Analysis
- Data preprocessing
- Feature engineering
- Model development
- Model evaluation
- Model comparison
- Hyperparameter optimization
- Customer churn risk segmentation
- Retention priority analysis
- Deployment workflow
- Business insights and recommendations
- Conclusion

## Model Performance

The project evaluated four classification models:

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 95.00% | 100.00% | 54.55% | 0.7059 | 0.9806 |
| Decision Tree | 96.00% | 88.89% | 72.73% | 0.8000 | 0.9964 |
| Random Forest | 95.00% | 100.00% | 54.55% | 0.7059 | 0.9928 |
| Gradient Boosting | **97.00%** | **100.00%** | 72.73% | **0.8421** | 0.9928 |

### Optimized Gradient Boosting

After hyperparameter optimization:

- Accuracy: **98.00%**
- Precision: **100.00%**
- Recall: **81.82%**
- F1-Score: **0.9000**
- ROC-AUC: **1.0000**
- Cross-validation F1-Score: **0.8693**

## Visualizations

The project's analytical and model visualizations are stored in:

```text
../visualizations/