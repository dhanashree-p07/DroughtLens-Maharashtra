
import pandas as pd

# Load seasonal rainfall data
df = pd.read_csv("dataset/maharashtra_seasonal_rainfall.csv")

# Keep monsoon data only
monsoon = df[df["Season"] == "Monsoon"].copy()

# Calculate historical average monsoon rainfall
historical_average = monsoon["Monthly_Rainfall_mm"].mean()

print("Historical Average Monsoon Rainfall:",
      round(historical_average, 2), "mm")

# Calculate rainfall deviation
monsoon["Rainfall_Deviation_Percent"] = (
    (monsoon["Monthly_Rainfall_mm"] - historical_average)
    / historical_average
) * 100

# Save results
monsoon.to_csv(
    "dataset/maharashtra_rainfall_deviation.csv",
    index=False
)

print("\nRAINFALL DEVIATION CALCULATED!")
print(monsoon)
