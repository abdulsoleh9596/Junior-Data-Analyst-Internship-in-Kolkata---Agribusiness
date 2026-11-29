"""
Week 2: Five-Stage Agribusiness Data Cleaning, Imputation & Normalization Pipeline
"""

import numpy as np
import pandas as pd

LGD_CROSSWALK = {
    "Burdwan": ("LGD_335", "Purba Bardhaman"),
    "Barddhaman": ("LGD_335", "Purba Bardhaman"),
    "Purba Bardhaman": ("LGD_335", "Purba Bardhaman"),
    "Hooghly": ("LGD_338", "Hooghly"),
    "Purba Medinipur": ("LGD_344", "Purba Medinipur"),
    "South 24 Parganas": ("LGD_343", "South 24 Parganas"),
    "Cuttack": ("LGD_381", "Cuttack"),
}

def clean_and_normalize():
    df = pd.read_csv("data/raw/eastern_india_agribusiness_raw.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values(["District_Raw", "Commodity", "Date"]).reset_index(drop=True)

    # Stage 1 & 2: LGD District Entity Resolution
    mapped = df["District_Raw"].map(LGD_CROSSWALK)
    df["LGD_Code"] = mapped.apply(lambda x: x[0])
    df["District_Clean"] = mapped.apply(lambda x: x[1])

    # Unit Standardization -> Metric Tonnes (MT)
    df["Arrival_MT"] = np.where(
        df["Arrival_Unit"] == "Bags_50kg", df["Arrival_Raw"] / 20.0,
        np.where(df["Arrival_Unit"] == "Quintal", df["Arrival_Raw"] / 10.0, df["Arrival_Raw"])
    ).round(2)

    # Stage 3: Missing Value Imputation (Linear Temporal Interpolation within Group)
    df["Modal_Price_Clean"] = df.groupby(["LGD_Code", "Commodity"])["Modal_Price_INR_Qtl"].transform(
        lambda s: s.interpolate(method="linear", limit_direction="both")
    )

    # Stage 4: Context-Aware Rolling 21-Day IQR Outlier Correction
    def cap_rolling_iqr(series):
        q1 = series.rolling(21, min_periods=5, center=True).quantile(0.25)
        q3 = series.rolling(21, min_periods=5, center=True).quantile(0.75)
        iqr = q3 - q1
        med = series.rolling(7, min_periods=1, center=True).median()
        is_outlier = (series < (q1 - 3.0 * iqr)) | (series > (q3 + 3.0 * iqr))
        return np.where(is_outlier, med, series)

    df["Modal_Price_Clean"] = df.groupby(["LGD_Code", "Commodity"])["Modal_Price_Clean"].transform(cap_rolling_iqr).round(2)

    # Core Week 1 & 2 Domain KPIs
    df["MSP_Realization_Ratio"] = (df["Modal_Price_Clean"] / df["MSP_INR_Qtl"]).round(3)
    df["Spatial_Arbitrage_Pct"] = (((df["Kolkata_Wholesale_Price"] - df["Modal_Price_Clean"]) / df["Modal_Price_Clean"]) * 100.0).round(2)
    df["Rainfall_Departure_Pct"] = (((df["Seasonal_Rain_mm"] - df["Normal_Rain_mm"]) / df["Normal_Rain_mm"]) * 100.0).round(2)

    # Stage 5: Z-Score & Log1p Normalization
    df["Yield_ZScore"] = df.groupby("Commodity")["District_Yield_Kg_Ha"].transform(
        lambda s: ((s - s.mean()) / s.std()).round(3)
    )
    df["Arrival_Log1p"] = np.log1p(df["Arrival_MT"]).round(3)

    df.to_csv("data/cleaned/eastern_india_agribusiness_clean.csv", index=False)
    print("Cleaning & normalization complete. Saved to data/cleaned/eastern_india_agribusiness_clean.csv.")

if __name__ == "__main__":
    clean_and_normalize()
