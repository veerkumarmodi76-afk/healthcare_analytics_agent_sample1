# Healthcare Analytics Agent

## Overview

Healthcare Analytics Agent is an end-to-end analytics platform designed to help insurance managers make informed decisions using data, machine learning, and AI-generated business insights.

The system automatically analyzes insurance portfolios, predicts future claim costs, identifies customers likely to lapse, and generates executive-level recommendations through an interactive dashboard.

Instead of requiring managers to interpret raw data, statistical models, or spreadsheets, the platform converts analytical outputs into actionable business decisions.

---

## Problem Statement

Healthcare insurers manage thousands of policyholders and claims every day.

Decision-makers often face challenges such as:

* Increasing claim costs
* Declining portfolio profitability
* Customer attrition and policy lapses
* Lack of actionable insights from raw data

Traditional reporting systems provide metrics but do not explain what actions should be taken.

This project addresses that gap by combining analytics, predictive modeling, and AI-generated recommendations into a single workflow.

---

## Objectives

* Analyze portfolio performance using actuarial and insurance metrics.
* Predict future claim costs using machine learning.
* Predict policy lapse risk and identify retention opportunities.
* Generate executive commentary and recommendations automatically.
* Provide an interactive dashboard for business users.

---

## System Architecture

```text
Insurance Data
       │
       ▼
Data Cleaning & Preprocessing
       │
       ▼
Feature Engineering
       │
       ▼
 ┌──────────────┬──────────────┐
 ▼              ▼              ▼

Portfolio     Cost Risk     Lapse Risk
Analytics     Prediction    Prediction

(Member 1)    (Member 2)    (Member 3)

 ▼              ▼              ▼

Portfolio     Risk Scores    Retention Scores
Metrics

       └──────────┬──────────┘
                  ▼

        AI Commentary Agent
             (Member 4)

                  ▼

      Executive Recommendations

                  ▼

         Streamlit Dashboard

                  ▼

          Management Decision
```

---

## Project Structure

```text
Healthcare-Analytics-Agent/

├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── data/
│   ├── portfolio/
│   ├── prediction/
│   ├── lapse/
│   └── agent/
│
├── models/
│
├── outputs/
│
├── dashboard/
│
├── reports/
│
├── requirements.txt
└── README.md
```

---

## Module Description

### 1. Data Pipeline

Responsible for:

* Data loading
* Data cleaning
* Missing value handling
* Feature engineering

Output:

```text
processed_data.csv
```

---

### 2. Portfolio Analytics

Calculates insurance portfolio metrics such as:

* Claim Frequency
* Claim Severity
* Loss Ratio

Output:

```text
portfolio_metrics.csv
```

---

### 3. Cost Risk Prediction

Machine Learning Model:

* XGBoost Regressor

Purpose:

Predict expected claim costs for policyholders.

Output:

```text
member_risk_scores.csv
```

---

### 4. Lapse Risk Prediction

Machine Learning Model:

* XGBoost Classifier

Purpose:

Predict which policyholders are likely to lapse.

Output:

```text
lapse_risk_scores.csv
```

---

### 5. AI Commentary Agent

Combines outputs from all analytical modules and generates:

* Executive summaries
* Business insights
* Actionable recommendations

Example:

"Portfolio profitability is under pressure due to a loss ratio exceeding 1.0. High-risk members should be monitored and retention campaigns should target customers with elevated lapse probability."

---

### 6. Dashboard

Built using Streamlit.

Features:

* Portfolio Metrics View
* Claim Cost Prediction View
* Lapse Risk View
* AI Commentary
* Business Recommendations

---

## Technologies Used

### Data Processing

* Python
* Pandas
* NumPy

### Machine Learning

* Scikit-learn
* XGBoost

### Visualization

* Streamlit

### Model Persistence

* Joblib

### AI Layer

* Rule-based Recommendation Engine
* Extensible to LLM-based Agents

---

## Workflow

### Step 1

Load insurance data.

### Step 2

Clean and preprocess data.

### Step 3

Generate analytical features.

### Step 4

Run Portfolio Analytics.

### Step 5

Predict Claim Costs.

### Step 6

Predict Lapse Risk.

### Step 7

Generate AI Commentary.

### Step 8

Display insights on Dashboard.

---

## Running the Project

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Portfolio Analytics

```bash
python src/portfolio/main.py
```

### Run Cost Prediction

```bash
python src/prediction/main.py
```

### Run Lapse Prediction

```bash
python src/lapse/main.py
```

### Run AI Agent

```bash
python src/agent/main.py
```

### Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

## Future Enhancements

* Real-time database integration
* Automated daily pipeline execution
* Cloud deployment
* Interactive chatbot for managers
* Retrieval-Augmented Generation (RAG)
* Explainable AI using SHAP
* Email-based executive reports
* Multi-company portfolio monitoring

---

## Business Impact

The Healthcare Analytics Agent enables insurers to:

* Detect high-risk policyholders early
* Reduce policy lapses
* Improve pricing decisions
* Monitor portfolio profitability
* Support data-driven management decisions

The platform transforms raw insurance data into actionable business intelligence, reducing the gap between analytics and decision-making.

---

## Team Responsibilities

### Member 1

Portfolio Analytics

* Claim Frequency
* Claim Severity
* Loss Ratio

### Member 2

Cost Risk Prediction

* Model Training
* Risk Scoring
* Model Evaluation

### Member 3

Lapse Risk Prediction

* Lapse Modeling
* Retention Scoring
* Churn Analysis

### Member 4

AI Agent & Dashboard

* Insight Generation
* Recommendations
* Dashboard Development
* Executive Reporting
