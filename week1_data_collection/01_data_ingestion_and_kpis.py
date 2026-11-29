"""
Week 1: Strategic Data Collection & Agribusiness Market KPI Engine
Role: Junior Data Analyst — Agribusiness (Kolkata)
Author: Abdul Soleh
"""

import os
import numpy as np
import pandas as pd

np.random.seed(42)
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/cleaned", exist_ok=True)

def simulate_public_data_ingestion():
    districts = [
        {"raw_name": "Burdwan", "state": "West Bengal", "crop": "Aman Paddy", "msp": 2300.0, "base_rain": 1150.0},
        {"raw_name": "Purba Bardhaman", "state": "West Bengal", "crop": "Jyoti Potato", "msp": 1400.0, "base_rain": 1150.0},
        {"raw_name": "Hooghly", "state": "West Bengal", "crop": "Jyoti Potato", "msp": 1400.0, "base_rain": 1180.0},
        {"raw_name": "Purba Medinipur", "state": "West Bengal", "crop": "Aman Paddy", "msp": 2300.0, "base_rain": 1320.0},
        {"raw_name": "South 24 Parganas", "state": "West Bengal", "crop": "Aman Paddy", "msp": 2300.0, "base_rain": 1410.0},
        {"raw_name": "Cuttack", "state": "Odisha", "crop": "Aman Paddy", "msp": 2300.0, "base_rain": 1240.0},
    ]

    records = []
    dates = pd.date_range("2025-10-01", "2026-09-30", freq="D")

    for dt in dates:
        month = dt.month
        for d in districts:
            # Simulate seasonal harvest glut (Dec-Jan for Potato; Nov-Dec for Aman Paddy)
            is_glut = (d["crop"] == "Jyoti Potato" and month in [12, 1]) or (d["crop"] == "Aman Paddy" and month in [11, 12])
            unit = "Bags_50kg" if np.random.rand() < 0.15 else ("Quintal" if np.random.rand() < 0.25 else "MT")
            base_arr = np.random.uniform(180, 360) if is_glut else np.random.uniform(45, 130)

            if unit == "Bags_50kg":
                raw_arrival = round(base_arr * 20.0, 1)
            elif unit == "Quintal":
                raw_arrival = round(base_arr * 10.0, 1)
            else:
                raw_arrival = round(base_arr, 2)

            price_factor = np.random.uniform(0.84, 0.96) if is_glut else np.random.uniform(1.02, 1.28)
            modal_price = round(d["msp"] * price_factor, 2)

            # Inject intentional dirty values for Week 2 cleaning demonstration
            if np.random.rand() < 0.004:
                modal_price *= 10.0  # Typographical decimal shift outlier
            if np.random.rand() < 0.03:
                modal_price = np.nan  # Missing weather/mandi feed

            rain_actual = round(d["base_rain"] * np.random.uniform(0.76, 1.18), 1)
            yield_kgha = round(3150 + (rain_actual - d["base_rain"]) * 1.4 + np.random.normal(0, 120), 1)

            records.append({
                "Date": dt.strftime("%Y-%m-%d"),
                "State": d["state"],
                "District_Raw": d["raw_name"],
                "Commodity": d["crop"],
                "Arrival_Raw": raw_arrival,
                "Arrival_Unit": unit,
                "Modal_Price_INR_Qtl": modal_price,
                "MSP_INR_Qtl": d["msp"],
                "Kolkata_Wholesale_Price": round(d["msp"] * price_factor * 1.19, 2),
                "Seasonal_Rain_mm": rain_actual,
                "Normal_Rain_mm": d["base_rain"],
                "District_Yield_Kg_Ha": yield_kgha
            })

    df = pd.DataFrame(records)
    df.to_csv("data/raw/eastern_india_agribusiness_raw.csv", index=False)
    print(f"Ingested {len(df):,} raw multi-source agribusiness records to data/raw/eastern_india_agribusiness_raw.csv.")

if __name__ == "__main__":
    simulate_public_data_ingestion()
