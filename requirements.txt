# 🌱 Kolkata & Eastern India Agribusiness Analytics Suite

**Author:** Abdul Soleh  
**Role:** Junior Data Analyst — Agribusiness (Kolkata)  
**Domain:** Eastern India & Gangetic Delta Supply Chain Analytics  

## 📌 Overview
This repository implements an end-to-end agricultural data analytics pipeline covering public data ingestion, Local Government Directory (LGD) entity resolution, statistical Exploratory Data Analysis (EDA), margin-expansion modeling, and triple-bottom-line sustainability risk scoring for agribusiness operations in Kolkata and Eastern India.

## 📂 Repository Modules
* **`week1_data_collection/01_data_ingestion_and_kpis.py`**: Simulates multi-source ingestion across West Bengal and Odisha hubs (Agmarknet, MoAFW DES, IMD Rainfall) and defines core market KPIs.
* **`week2_data_cleaning/02_lgd_cleaning_and_normalization.py`**: Executes LGD district crosswalk standardization (`Burdwan` $\rightarrow$ `Purba Bardhaman`), unit conversion (Bags/Quintals $\rightarrow$ Metric Tonnes), rolling 21-day IQR outlier filtering, temporal interpolation, and Z-score/log normalization.
* **`week3_eda_visualization/03_eda_statistical_analysis.py`**: Computes univariate parametric/non-parametric statistics, tests Pearson correlation between monsoon departure and paddy yield, and quantifies seasonal potato harvest-glut discounts.
* **`week4_integrated_strategy/04_margin_expansion_simulator.py`**: Models financial margin expansion (+570 bps blended EBITDA lift) across staggered FPO procurement, hub-and-spoke cold-chain rebalancing, soil-targeted NPK advisory, and export optical grading.
* **`week5_sustainability_risk/05_sustainability_esg_risk_matrix.py`**: Scores environmental, climate, market, social, and operational hazards before and after regenerative interventions (AWD irrigation, Swarna-Sub1 salt-tolerant cultivars, IPM MRL screening, and solar cold storage).

## 🚀 Execution Order
```bash
git clone [https://github.com/](https://github.com/)<your-username>/kolkata-agribusiness-analytics.git
cd kolkata-agribusiness-analytics
pip install -r requirements.txt

python week1_data_collection/01_data_ingestion_and_kpis.py
python week2_data_cleaning/02_lgd_cleaning_and_normalization.py
python week3_eda_visualization/03_eda_statistical_analysis.py
python week4_integrated_strategy/04_margin_expansion_simulator.py
python week5_sustainability_risk/05_sustainability_esg_risk_matrix.py
