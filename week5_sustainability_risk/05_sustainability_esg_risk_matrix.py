"""
Week 5: Agribusiness Sustainability & Climate-Operational Risk Assessment Engine
"""

import pandas as pd

def evaluate_sustainability_risks():
    esg_risks = [
        {
            "Risk_ID": "E1",
            "Hazard": "Delta Soil Salinity & Cyclone Storm Surge",
            "Domain": "Environmental / Climate",
            "Likelihood_Init": 4, "Severity_Init": 5,
            "Mitigation": "Salt-tolerant Swarna-Sub1 paddy cultivars + parametric weather insurance",
            "Likelihood_Res": 3, "Severity_Res": 2
        },
        {
            "Risk_ID": "E2",
            "Hazard": "Boro Paddy Aquifer Groundwater Depletion",
            "Domain": "Environmental / Resource",
            "Likelihood_Init": 4, "Severity_Init": 4,
            "Mitigation": "Alternate Wetting & Drying (AWD) irrigation (-28% water, -40% methane)",
            "Likelihood_Res": 2, "Severity_Res": 3
        },
        {
            "Risk_ID": "M1",
            "Hazard": "EU/APEDA Export Pesticide MRL Rejection",
            "Domain": "Market / Governance",
            "Likelihood_Init": 3, "Severity_Init": 5,
            "Mitigation": "Integrated Pest Management (IPM) + pre-shipment NABL LC-MS/MS screening",
            "Likelihood_Res": 1, "Severity_Res": 4
        },
        {
            "Risk_ID": "S1",
            "Hazard": "Smallholder Distress Selling & Supplier Attrition",
            "Domain": "Social / Supply Chain",
            "Likelihood_Init": 3, "Severity_Init": 3,
            "Mitigation": "Digital mandi-linked transparent FPO floor pricing & warehouse pledge loans",
            "Likelihood_Res": 1, "Severity_Res": 2
        },
        {
            "Risk_ID": "O1",
            "Hazard": "Cold-Storage Summer Grid Outages & Diesel OPEX",
            "Domain": "Operational / Energy",
            "Likelihood_Init": 2, "Severity_Init": 4,
            "Mitigation": "Rooftop Solar PV + phase-change thermal energy storage (-32% electricity OPEX)",
            "Likelihood_Res": 1, "Severity_Res": 2
        }
    ]

    df = pd.DataFrame(esg_risks)
    df["Initial_Risk_Score"] = df["Likelihood_Init"] * df["Severity_Init"]
    df["Residual_Risk_Score"] = df["Likelihood_Res"] * df["Severity_Res"]
    df["Risk_Reduction_Pct"] = (((df["Initial_Risk_Score"] - df["Residual_Risk_Score"]) / df["Initial_Risk_Score"]) * 100.0).round(1)

    print("=== WEEK 5 SUSTAINABILITY & ESG RISK MITIGATION SCORECARD ===")
    print(df[["Risk_ID", "Hazard", "Domain", "Initial_Risk_Score", "Residual_Risk_Score", "Risk_Reduction_Pct"]].to_string(index=False))

if __name__ == "__main__":
    evaluate_sustainability_risks()
