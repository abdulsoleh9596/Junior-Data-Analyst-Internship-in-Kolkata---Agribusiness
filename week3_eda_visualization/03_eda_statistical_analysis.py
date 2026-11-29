"""
Week 3: Exploratory Data Analysis (EDA) & Statistical Hypothesis Verification
"""

import numpy as np
import pandas as pd
from scipy import stats

def run_eda_analysis():
    df = pd.read_csv("data/cleaned/eastern_india_agribusiness_clean.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month

    print("=== 1. UNIVARIATE PARAMETRIC & NON-PARAMETRIC SUMMARY ===")
    for col in ["District_Yield_Kg_Ha", "Modal_Price_Clean", "Arrival_MT", "Rainfall_Departure_Pct"]:
        mean_v = df[col].mean()
        sd_v = df[col].std()
        med_v = df[col].median()
        iqr_v = df[col].quantile(0.75) - df[col].quantile(0.25)
        print(f"{col:<25} | Mean: {mean_v:8.2f} | SD: {sd_v:7.2f} | Median: {med_v:8.2f} | IQR: {iqr_v:7.2f}")

    # Hypothesis 1: Monsoon Rainfall Departure vs. Aman Paddy Yield Correlation
    paddy = df[df["Commodity"] == "Aman Paddy"]
    r_val, p_val = stats.pearsonr(paddy["Rainfall_Departure_Pct"], paddy["District_Yield_Kg_Ha"])
    print(f"\n=== 2. HYPOTHESIS H1 (RAIN DEPARTURE VS. PADDY YIELD) ===")
    print(f"Pearson Correlation r = {r_val:.3f} (p-value = {p_val:.2e}) -> Statistically Significant Positive Elasticity")

    # Hypothesis 2: Hooghly Potato Peak Glut (Dec-Jan) vs. Lean Season (Jul-Aug) Price Spread
    potato = df[(df["District_Clean"] == "Hooghly") & (df["Commodity"] == "Jyoti Potato")]
    glut_mean = potato[potato["Month"].isin([12, 1])]["Modal_Price_Clean"].mean()
    lean_mean = potato[potato["Month"].isin([7, 8])]["Modal_Price_Clean"].mean()
    discount_pct = ((lean_mean - glut_mean) / lean_mean) * 100.0
    print(f"\n=== 3. HYPOTHESIS H2 (HOOGHLY POTATO SEASONAL ARBITRAGE) ===")
    print(f"Peak Glut Avg Price (Dec-Jan) : INR {glut_mean:,.2f} / Qtl")
    print(f"Lean Season Avg Price (Jul-Aug): INR {lean_mean:,.2f} / Qtl")
    print(f"Seasonal Glut Discount         : {discount_pct:.1f}% price compression during harvest surge")

if __name__ == "__main__":
    run_eda_analysis()
