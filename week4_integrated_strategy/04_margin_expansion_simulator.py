"""
Week 4: Integrated Business Intelligence & Margin-Expansion Impact Model
"""

import pandas as pd

def simulate_strategic_recommendations():
    initiatives = [
        {
            "Initiative": "1. Staggered FPO Forward Procurement",
            "Annual_Revenue_INR_Cr": 42.0,
            "Baseline_Margin_Pct": 11.2,
            "Projected_Margin_Pct": 16.8,
            "Key_Mechanism": "Pre-harvest forward contracts anchored to 14-day Agmarknet rolling bands"
        },
        {
            "Initiative": "2. Hub-and-Spoke Cold-Chain Rebalancing",
            "Annual_Revenue_INR_Cr": 28.5,
            "Baseline_Margin_Pct": 8.5,
            "Projected_Margin_Pct": 14.2,
            "Key_Mechanism": "Refrigerated shuttle routes shifting 108% rural overflow to 61% NH-16 hubs"
        },
        {
            "Initiative": "3. Soil-Targeted NPK & Micro-Irrigation",
            "Annual_Revenue_INR_Cr": 19.0,
            "Baseline_Margin_Pct": 14.0,
            "Projected_Margin_Pct": 18.6,
            "Key_Mechanism": "Soil Health Card custom micronutrients + solar drip FPO buyback bundling"
        },
        {
            "Initiative": "4. FPO Optical Sorting & Export Grading",
            "Annual_Revenue_INR_Cr": 35.5,
            "Baseline_Margin_Pct": 16.5,
            "Projected_Margin_Pct": 23.4,
            "Key_Mechanism": "Captures $68/MT FOB export premium via Haldia/Kolkata ports"
        }
    ]

    df = pd.DataFrame(initiatives)
    df["Margin_Gain_bps"] = ((df["Projected_Margin_Pct"] - df["Baseline_Margin_Pct"]) * 100).astype(int)
    df["Incremental_EBITDA_Cr"] = (
        df["Annual_Revenue_INR_Cr"] * (df["Projected_Margin_Pct"] - df["Baseline_Margin_Pct"]) / 100.0
    ).round(2)

    blended_base = (df["Annual_Revenue_INR_Cr"] * df["Baseline_Margin_Pct"]).sum() / df["Annual_Revenue_INR_Cr"].sum()
    blended_proj = (df["Annual_Revenue_INR_Cr"] * df["Projected_Margin_Pct"]).sum() / df["Annual_Revenue_INR_Cr"].sum()

    print("=== WEEK 4 STRATEGIC MARGIN EXPANSION MODEL ===")
    print(df[["Initiative", "Baseline_Margin_Pct", "Projected_Margin_Pct", "Margin_Gain_bps", "Incremental_EBITDA_Cr"]].to_string(index=False))
    print(f"\nBlended Portfolio Margin: {blended_base:.2f}% -> {blended_proj:.2f}% (+{(blended_proj - blended_base)*100:.0f} bps)")
    print(f"Total Incremental Annual Operating Profit: INR {df['Incremental_EBITDA_Cr'].sum():.2f} Crore")

if __name__ == "__main__":
    simulate_strategic_recommendations()
