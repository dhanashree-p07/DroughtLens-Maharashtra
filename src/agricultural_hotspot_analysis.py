
import pandas as pd
import numpy as np
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load combined rainfall and NDVI data
input_file = BASE_DIR / "dataset" / "beed_combined_stress_assessment_2025.csv"

df = pd.read_csv(input_file)

# Calculate rainfall stress
# Larger rainfall deficit = higher stress
df["Rainfall_Stress_Score"] = (
    (-df["Rainfall_Deviation_Percent"] / 30) * 100
).clip(0, 100)

# Calculate vegetation stress
# Lower NDVI = higher possible vegetation stress
df["Vegetation_Stress_Score"] = (
    ((0.5 - df["Average_NDVI"]) / 0.5) * 100
).clip(0, 100)

# Combined experimental agricultural stress score
df["Agricultural_Stress_Score"] = (
    0.5 * df["Rainfall_Stress_Score"]
    + 0.5 * df["Vegetation_Stress_Score"]
)

# Assign experimental categories
def classify_stress(score):
    if score >= 70:
        return "Severe"
    elif score >= 50:
        return "High"
    elif score >= 30:
        return "Moderate"
    else:
        return "Low"

df["Agricultural_Stress_Level"] = (
    df["Agricultural_Stress_Score"].apply(classify_stress)
)

# Rank locations from highest to lowest stress
df = df.sort_values(
    by="Agricultural_Stress_Score",
    ascending=False
)

df["Hotspot_Rank"] = range(1, len(df) + 1)

# Save results
output_file = BASE_DIR / "dataset" / "beed_agricultural_hotspots_2025.csv"

df.to_csv(output_file, index=False)

print("\nAGRICULTURAL STRESS HOTSPOT ANALYSIS")
print("-----------------------------------")

print("Total grid cells:", len(df))

print("\nStress distribution:")
print(df["Agricultural_Stress_Level"].value_counts())

print("\nTOP 10 AGRICULTURAL STRESS HOTSPOTS:")
print(
    df[
        [
            "Hotspot_Rank",
            "LATITUDE",
            "LONGITUDE",
            "Rainfall_Deviation_Percent",
            "Average_NDVI",
            "Agricultural_Stress_Score",
            "Agricultural_Stress_Level"
        ]
    ].head(10).to_string(index=False)
)

print("\nResults saved successfully!")
print(output_file)
