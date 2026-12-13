
import xarray as xr
import pandas as pd

file_path = "dataset/maharashtra_rainfall_2015_2025.nc"

ds = xr.open_dataset(file_path)

# Approximate Beed bounding box
rain = ds["RAINFALL"].sel(
    LATITUDE=slice(18.542, 19.442),
    LONGITUDE=slice(74.808, 76.734)
)

# Select monsoon months: June to September
monsoon = rain.where(
    rain["TIME"].dt.month.isin([6, 7, 8, 9]),
    drop=True
)

# Calculate monsoon rainfall total for each grid cell and year
yearly_rainfall = monsoon.groupby("TIME.year").sum(
    dim="TIME",
    skipna=True,
    min_count=90
)

# Use available historical years, excluding 2025
historical = yearly_rainfall.sel(
    year=[2015, 2016, 2017, 2019, 2020, 2021, 2022, 2023]
)

historical_average = historical.mean(
    dim="year",
    skipna=True
)

# Get 2025 rainfall
rainfall_2025 = yearly_rainfall.sel(year=2025)

# Calculate percentage deviation
deviation = (
    (rainfall_2025 - historical_average)
    / historical_average
) * 100

# Create output table
df = pd.DataFrame({
    "LATITUDE": rainfall_2025["LATITUDE"].values.repeat(
        len(rainfall_2025["LONGITUDE"])
    ),
    "LONGITUDE": list(rainfall_2025["LONGITUDE"].values)
    * len(rainfall_2025["LATITUDE"]),
    "Rainfall_2025_mm": rainfall_2025.values.flatten(),
    "Historical_Average_mm": historical_average.values.flatten(),
    "Rainfall_Deviation_Percent": deviation.values.flatten()
})

df = df.dropna()

df.to_csv(
    "dataset/beed_rainfall_anomaly_2025.csv",
    index=False
)

print("\nBEED RAINFALL ANOMALY REPORT - 2025")
print("-----------------------------------")
print("Valid grid cells:", len(df))
print(
    "Average 2025 rainfall:",
    round(df["Rainfall_2025_mm"].mean(), 2), "mm"
)
print(
    "Historical average:",
    round(df["Historical_Average_mm"].mean(), 2), "mm"
)
print(
    "Average rainfall deviation:",
    round(df["Rainfall_Deviation_Percent"].mean(), 2), "%"
)

print("\nSaved: dataset/beed_rainfall_anomaly_2025.csv")

ds.close()
