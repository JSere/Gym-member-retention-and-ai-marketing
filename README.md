# 🏋️‍♂️ Sports Gym & CrossFit Member Retention & AI-Driven Growth Platform

## 📌 Project Overview
The **Sports Gym & CrossFit Member Retention & AI-Driven Growth Platform** is an end-to-end data analytics and predictive modeling solution designed to combat member churn in fitness centers. Traditional gym management relies on reactive cancellation processing; this platform introduces a **proactive, data-driven strategy** by combining automated data pipelines (ETL), relational database architecture (PostgreSQL), machine learning churn prediction (Random Forest), and AI-generated retention marketing campaigns.

---

## 🛠️ Tech Stack & Architecture
- **Language:** Python (Pandas, NumPy, Scikit-learn, Joblib)
- **Database & Queries:** PostgreSQL (CTEs, Window Functions, Relational Schemas)
- **Data Quality & Testing:** Pytest
- **Business Intelligence & Visualization:** Tableau Public
- **Version Control:** Git & GitHub

### 📂 Repository Structure
```text
proyecto_final/
├── assets/                # Visual diagrams and dashboard screenshots
├── data/
│   ├── processed/         # Cleaned datasets and generated campaign lists (CSV)
│   └── raw/               # Original raw data files
├── sql/                   # PostgreSQL schema definitions and analytical queries
├── src/                   # Core Python pipeline, ETL, ML training, and AI module
│   ├── gym_churn_model.pkl# Serialized Machine Learning model
│   ├── ai_marketing_module.py # Automated AI win-back campaign generator
│   └── train_churn_model.py   # Model tuning and training script
├── test/                  # Automated data quality validation tests (Pytest)
└── README.md              # Project documentation