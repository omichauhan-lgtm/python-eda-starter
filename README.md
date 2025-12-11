# 📊 E-Commerce Sales Analytics (EDA)

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python) ![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas) ![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

A professional-grade Exploratory Data Analysis (EDA) project demonstrating 2024 best practices in Python data engineering and visualization.

This project creates a **realistic synthetic dataset** with intentional anomalies (outliers, missing values, logic errors) to simulate real-world data cleaning challenges, effectively bridging the gap between academic theory and production-grade analytics.

## 🚀 Key Features
- **Object-Oriented Design**: Analysis logic encapsulated in reusable classes.
- **Robust Data Pipeline**: Type-hinted methods for loading, cleaning, and transformation.
- **Advanced Anomaly Injection**: Simulates "dirty data" like negative prices and logic breaches.
- **Statistical Visualization**: Professional Seaborn plots for correlation and variance analysis.

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

## ⚡ Usage

**1. Generate Data**
Create a new 5,000-record dataset with intentional flaws:
```bash
python src/generate_dataset.py
```

**2. Run Analysis**
Execute the cleaning pipeline and generate plots:
```bash
python src/analysis.py
```

## 📈 Insights Generated
The analysis pipeline automatically produces:
1.  **Revenue Trends**: Monthly aggregation handling missing dates.
2.  **Category Performance**: Boxplots identifying high-variance product segments.
3.  **Correlation Matrix**: Heatmap revealing relationships between Price, Quantity, and Ratings.

## 🎓 About the Author
Engineered by **Omii Chauhan** as part of a rigorous study into high-performance Python analytics structures. This project serves as a template for scalable EDA workflows.
