
import xarray as xr
import pandas as pd
import numpy as np

# Load combined rainfall data
file_path = "dataset/maharashtra_rainfall_2015_2025.nc"
ds = xr.open_dataset(file_path)

rain = ds["RAINFALL"]

# Select monsoon months: June, July, August, September
monsoon = rain.where(
    rain.TIME.dt.month.isin([6, 7, 8, 9]),
    drop=True
)

# Calculate total monsoon rainfall for each year and grid cell
yearly = monsoon.groupby("TIME.year").sum(
    dim="TIME", skipna=True, min_count=1
)

# Count valid daily observations
valid_days = monsoon.notnull().groupby(
    "TIME.year"
).sum(dim="TIME")

# Keep grid cells with at least 90 valid monsoon days
yearly = yearly.where(valid_days >= 90)

# Calculate historical average for each grid cell
historical_avg = yearly.mean(dim="year", skipna=True)

# Calculate rainfall deviation percentage
deviation = (
    (yearly - historical_avg) / historical_avg
) * 100

# Convert data into a table
rain_df = yearly.to_dataframe(name="Monsoon_Rainfall_mm").reset_index()
dev_df = deviation.to_dataframe(
    name="Rainfall_Deviation_Percent"
).reset_index()

df = rain_df.merge(
    dev_df,
    on=["year", "LATITUDE", "LONGITUDE"]
)

# Remove invalid values
df = df.replace([np.inf, -np.inf], np.nan)
df = df.dropna()

# Assign experimental drought labels
def classify_risk(value):
    if value > -10:
        return "Low"
    elif value > -20:
        return "Moderate"
    elif value > -30:
        return "High"
    else:
        return "Severe"

df["Drought_Risk"] = df[
    "Rainfall_Deviation_Percent"
].apply(classify_risk)

# Save ML dataset
df.to_csv(
    "dataset/drought_ml_dataset.csv",
    index=False
)

print("ML DATASET CREATED!")
print("Total observations:", len(df))
print("\nRisk distribution:")
print(df["Drought_Risk"].value_counts())

print("\nFirst 10 rows:")
print(df.head(10))

ds.close()
