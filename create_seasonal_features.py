
import pandas as pd

# Load monthly rainfall data
df = pd.read_csv("dataset/maharashtra_monthly_features.csv")

# Define seasons
def get_season(month):
    if month in [1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Pre-Monsoon"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    else:
        return "Post-Monsoon"

df["Season"] = df["Month"].apply(get_season)

# Calculate seasonal rainfall
seasonal = df.groupby(
    ["Year", "Season"]
)["Monthly_Rainfall_mm"].sum().reset_index()

# Save seasonal rainfall
seasonal.to_csv(
    "dataset/maharashtra_seasonal_rainfall.csv",
    index=False
)

print("SEASONAL RAINFALL CREATED SUCCESSFULLY!")
print(seasonal.head(20))
