# Customer Churn Prediction & Retention Analytics

<p align="center">
  <b>End-to-End Machine Learning Capstone Project</b><br>
  Predict customer churn, quantify retention risk, and prioritize actionable retention strategies.
</p>

---

## 📌 Project Overview

Customer churn is a major business challenge for subscription-based and service businesses. This project develops an end-to-end machine learning workflow to identify customers who are likely to churn and convert model predictions into practical retention priorities.

The project covers:

- Exploratory Data Analysis (EDA)
- Data preprocessing and feature engineering
- Multiple machine learning models
- Model evaluation and comparison
- Gradient Boosting hyperparameter optimization
- Customer churn probability prediction
- Risk segmentation
- Contract-based retention prioritization
- Streamlit deployment
- Professional reporting and presentation

The final solution uses an **optimized Gradient Boosting classifier** as the primary prediction model.

---

## 🎯 Objectives

1. Understand customer characteristics associated with churn.
2. Prepare customer data for machine learning.
3. Compare multiple classification algorithms.
4. Optimize the strongest baseline model.
5. Predict individual customer churn probability.
6. Segment customers into Low, Medium, and High Risk.
7. Translate predictions into actionable retention priorities.
8. Provide a deployable customer churn prediction interface.

---

## 📊 Dataset

The project analyzes **500 customer records** with customer tenure, billing, contract, payment, and demographic/service-related information.

### Core Features

| Feature | Description |
|---|---|
| `tenure` | Number of months the customer has remained with the company |
| `MonthlyCharges` | Customer's monthly charges |
| `TotalCharges` | Customer's accumulated charges |
| `Contract` | Customer contract duration/type |
| `PaymentMethod` | Customer payment method |
| `PaperlessBilling` | Whether paperless billing is enabled |
| `SeniorCitizen` | Senior-citizen indicator |
| `Churn` | Target variable indicating churn/retention |

The raw dataset is stored in:

```text
data/raw/customer_churn.csv
```

Preprocessing is handled through the reusable pipeline in:

```text
src/preprocessing.py
```

---

## 🔬 Analytical Workflow

```text
Raw Customer Data
       ↓
Data Validation & Preprocessing
       ↓
Exploratory Data Analysis
       ↓
Feature Transformation
       ↓
Train/Test Split
       ↓
Model Training
       ↓
Model Comparison
       ↓
Gradient Boosting Optimization
       ↓
Customer Churn Prediction
       ↓
Risk Segmentation
       ↓
Retention Priority Analysis
       ↓
Streamlit Deployment
```

---

## 📈 Exploratory Data Analysis

The project investigates:

- Customer tenure distribution
- Monthly charge distribution
- Total charge distribution
- Contract distribution
- Payment method distribution
- Overall churn distribution
- Churn by contract type
- Monthly charges vs. total charges
- Tenure differences by churn status
- Numerical feature correlations

### Key EDA Insights

- Month-to-month customers show substantially greater churn exposure than customers on longer-term contracts.
- Longer customer tenure is associated with lower churn risk.
- Contract type is an important business-level churn signal.
- Billing and charge-related variables provide additional predictive information.
- These patterns support using both customer behavior and commercial attributes in the predictive model.

All project visualizations are available in [`visualizations/`](visualizations/).

---

## 📊 Visual Insights

The project includes 17 visualizations covering exploratory analysis, model evaluation, optimization, customer risk, and retention strategy.

### Customer Churn Distribution

![Customer Churn Distribution](visualizations/06_churn_distribution.png)

The dataset shows the overall balance between retained and churned customers.

### Churn by Contract Type

![Churn by Contract](visualizations/07_churn_by_contract.png)

Contract duration is an important churn signal, with month-to-month customers showing substantially higher churn exposure.

### Correlation Analysis

![Correlation Heatmap](visualizations/10_correlation_heatmap.png)

The correlation heatmap provides an overview of relationships among the numerical variables used in the analysis.

### Model ROC Comparison

![Comparative ROC Curve](visualizations/14_comparative_roc_curve.png)

The ROC curves demonstrate the strong discriminatory performance of the evaluated classification models.

### Gradient Boosting Optimization

![Gradient Boosting Optimization](visualizations/15_gradient_boosting_optimization_comparison.png)

The optimized Gradient Boosting model improves the baseline performance, particularly in recall and F1-score.

### Customer Risk Distribution

![Customer Churn Risk Distribution](visualizations/16_customer_churn_risk_distribution.png)

The final model classifies customers into actionable Low, Medium, and High churn-risk segments.

### Retention Priority Matrix

![Retention Priority Matrix](visualizations/17_retention_priority_matrix.png)

Combining contract type with predicted churn risk identifies the customer groups that should receive the highest retention priority.

> **More visualizations:** See the complete [visualization catalog](visualizations/README.md), which documents all 17 project visuals.

---

## 🤖 Machine Learning Models

Four classification models were evaluated:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Gradient Boosting

### Baseline Model Comparison

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 95.00% | 100.00% | 54.55% | 0.7059 | 0.9806 |
| Decision Tree | 96.00% | 88.89% | 72.73% | 0.8000 | **0.9964** |
| Random Forest | 95.00% | 100.00% | 54.55% | 0.7059 | 0.9928 |
| **Gradient Boosting** | **97.00%** | **100.00%** | **72.73%** | **0.8421** | **0.9928** |

Gradient Boosting provided the strongest overall baseline balance, particularly in terms of F1-score while maintaining 100% precision.

---

## ⚙️ Gradient Boosting Optimization

Hyperparameter optimization was performed using cross-validation.

```text
108 candidate configurations
×
5-fold cross-validation
=
540 model fits
```

### Best Parameters

| Parameter | Value |
|---|---:|
| `learning_rate` | 0.1 |
| `max_depth` | 4 |
| `min_samples_leaf` | 2 |
| `min_samples_split` | 10 |
| `n_estimators` | 100 |

### Best Cross-Validation Result

**Best CV F1-Score: 0.8693**

---

## 🏆 Optimized Model Performance

The optimized Gradient Boosting model achieved the following performance on the held-out test set:

| Metric | Score |
|---|---:|
| Accuracy | **98.00%** |
| Precision | **100.00%** |
| Recall | **81.82%** |
| F1-Score | **0.9000** |
| ROC-AUC | **1.0000** |

### Baseline → Optimized

| Metric | Baseline | Optimized | Change |
|---|---:|---:|---:|
| Accuracy | 97.00% | 98.00% | +1.00 pp |
| Precision | 100.00% | 100.00% | No change |
| Recall | 72.73% | 81.82% | **+9.09 pp** |
| F1-Score | 0.8421 | 0.9000 | **+0.0579** |
| ROC-AUC | 0.9928 | 1.0000 | +0.0072 |

The most important improvement is recall, meaning the optimized model identifies a larger proportion of actual churners while maintaining perfect precision on the evaluated test set.

> **Note:** The test set is relatively small, so these results should be validated on additional data before production-scale deployment.

---

## 🎯 Customer Risk Segmentation

The prediction layer converts churn probability into three business-oriented risk segments:

| Risk Segment | Probability | Customers | Share |
|---|---:|---:|---:|
| 🟢 Low Risk | `< 30%` | **447** | **89.4%** |
| 🟡 Medium Risk | `30% – 60%` | **2** | **0.4%** |
| 🔴 High Risk | `> 60%` | **51** | **10.2%** |
| **Total** | — | **500** | **100%** |

The **51 high-risk customers** represent the primary immediate retention opportunity.

---

## 💼 Retention Priority Analysis

The project goes beyond simply predicting churn by combining predicted risk with contract type.

The retention-priority matrix highlights the concentration of high-risk customers across contract categories.

### Key Priority

**High-risk month-to-month customers** should receive the highest immediate retention attention.

This enables businesses to move from:

```text
"Who might churn?"
```

to:

```text
"Who should we prioritize for retention?"
```

The complete matrix is available at:

[`visualizations/17_retention_priority_matrix.png`](visualizations/17_retention_priority_matrix.png)

---

## 🖥️ Streamlit Deployment

The project includes an interactive Streamlit application that allows users to enter customer information and receive:

- Predicted churn status
- Churn probability
- Customer risk segment
- Risk interpretation

Application source:

```text
deployment/app.py
```

Run locally with:

```bash
streamlit run deployment/app.py
```

### Example Prediction

```text
Actual Status     : Stayed
Predicted Status  : Stayed
Churn Probability : 0.30%
Risk Segment      : Low Risk
```

The deployment documentation is available in [`deployment/README.md`](deployment/README.md).

---

## 📂 Repository Structure

```text
Customer-Churn-Analytics/
│
├── data/
│   ├── raw/
│   │   └── customer_churn.csv
│   ├── processed/
│   │   └── README.md
│   └── README.md
│
├── deployment/
│   ├── app.py
│   └── README.md
│
├── presentation/
│   ├── customer_churn_analytics_presentation.pptx
│   ├── presentation_notes.md
│   └── README.md
│
├── reports/
│   ├── customer_churn_project_report.pdf
│   └── README.md
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── modeling.py
│   ├── prediction.py
│   └── README.md
│
├── visualizations/
│   ├── README.md
│   ├── 01_tenure_distribution.png
│   ├── 02_monthly_charges_boxplot.png
│   ├── 03_total_charges_violin.png
│   ├── 04_contract_distribution.png
│   ├── 05_payment_method_distribution.png
│   ├── 06_churn_distribution.png
│   ├── 07_churn_by_contract.png
│   ├── 08_monthly_vs_total_charges.png
│   ├── 09_tenure_by_churn.png
│   ├── 10_correlation_heatmap.png
│   ├── 11_logistic_confusion_matrix.png
│   ├── 12_decision_tree_structure.png
│   ├── 13_random_forest_feature_importance.png
│   ├── 14_comparative_roc_curve.png
│   ├── 15_gradient_boosting_optimization_comparison.png
│   ├── 16_customer_churn_risk_distribution.png
│   └── 17_retention_priority_matrix.png
│
├── capstone_project.ipynb
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## 🛠️ Technology Stack

### Programming & Analysis

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

### Machine Learning

- Logistic Regression
- Decision Tree
- Random Forest
- Gradient Boosting
- Cross-validation
- Hyperparameter optimization
- ROC-AUC evaluation

### Deployment

- Streamlit

### Documentation & Presentation

- Jupyter Notebook
- Markdown
- PDF reporting
- PowerPoint

---

## 🚀 Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Customer-Churn-Analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Analysis

Open the main notebook:

```text
capstone_project.ipynb
```

Run the notebook from top to bottom to reproduce the analysis, visualizations, model evaluation, optimization, and risk analysis.

---

## 🌐 Running the Application

Start the Streamlit application:

```bash
streamlit run deployment/app.py
```

The application provides an interactive interface for customer-level churn prediction and risk assessment.

---

## 📚 Project Documentation

| Resource | Location |
|---|---|
| Main Analysis | [`capstone_project.ipynb`](capstone_project.ipynb) |
| Project Report | [`reports/customer_churn_project_report.pdf`](reports/customer_churn_project_report.pdf) |
| Presentation | [`presentation/customer_churn_analytics_presentation.pptx`](presentation/customer_churn_analytics_presentation.pptx) |
| Presentation Notes | [`presentation/presentation_notes.md`](presentation/presentation_notes.md) |
| Data Documentation | [`data/README.md`](data/README.md) |
| Source Documentation | [`src/README.md`](src/README.md) |
| Deployment Documentation | [`deployment/README.md`](deployment/README.md) |
| Visualization Catalog | [`visualizations/README.md`](visualizations/README.md) |

---

## 📌 Key Business Recommendations

1. **Prioritize the 51 high-risk customers** for immediate retention action.
2. Focus strongly on **high-risk month-to-month customers**.
3. Use churn probability to rank customers instead of relying only on a binary churn label.
4. Develop targeted retention offers based on tenure, contract type, and billing behavior.
5. Monitor model recall and F1-score during future model updates.
6. Continuously retrain and validate the model as new customer data becomes available.
7. Validate probability calibration and model stability before automating high-impact customer decisions.

---

## ⚠️ Limitations

- The evaluated dataset contains only 500 customer records.
- Test-set metrics may vary on a larger or different customer population.
- A ROC-AUC of 1.0000 on this test set should not be interpreted as guaranteed real-world performance.
- Additional temporal validation and probability calibration would strengthen production readiness.
- Business retention actions should consider customer value, cost of intervention, and operational constraints alongside model risk.

---

## 🔮 Future Improvements

- Add probability calibration.
- Perform time-based validation on future customer records.
- Introduce explainable-AI techniques such as SHAP.
- Add automated model monitoring.
- Connect the application to a live customer database.
- Add customer lifetime value to retention prioritization.
- Build automated retention campaign recommendations.
- Evaluate additional ensemble and boosting algorithms.
- Deploy the model through a production API.

---

## 👤 Author

**Vaibhav Shukla**

Customer Churn Prediction & Retention Analytics  
Machine Learning • Data Analytics • Python • Streamlit

---

## ⭐ Project Summary

This project demonstrates a complete machine-learning lifecycle:

> **Analyze → Prepare → Model → Optimize → Predict → Segment → Prioritize → Deploy**

Rather than stopping at model accuracy, the project converts churn predictions into **customer-level risk intelligence and actionable retention priorities**.

---

### License

This project is distributed under the license included in [`LICENSE`](LICENSE).
