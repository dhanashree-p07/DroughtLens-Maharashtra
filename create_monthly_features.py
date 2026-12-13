
import xarray as xr
import pandas as pd

# Load combined historical data
file_path = "dataset/maharashtra_rainfall_2015_2025.nc"

ds = xr.open_dataset(file_path)

# Calculate average rainfall across grid cells for each day
daily = ds["RAINFALL"].mean(
    dim=["LATITUDE", "LONGITUDE"],
    skipna=True
).to_series()

# Convert daily rainfall into a DataFrame
df = daily.reset_index()
df.columns = ["Date", "Average_Daily_Rainfall_mm"]

# Extract year and month
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

# Calculate monthly average daily rainfall
monthly = df.groupby(
    ["Year", "Month"]
)["Average_Daily_Rainfall_mm"].mean().reset_index()

# Calculate monthly total using daily averages
monthly["Monthly_Rainfall_mm"] = (
    df.groupby(["Year", "Month"])["Average_Daily_Rainfall_mm"]
    .sum().values
)

# Save CSV
monthly.to_csv(
    "dataset/maharashtra_monthly_features.csv",
    index=False
)

print("MONTHLY FEATURES CREATED SUCCESSFULLY!")
print(monthly.head(15))

ds.close()
