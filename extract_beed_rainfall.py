
import xarray as xr
import pandas as pd

file_path = "dataset/maharashtra_rainfall_2015_2025.nc"

ds = xr.open_dataset(file_path)

# Select Beed's approximate geographic bounding box
beed_rain = ds["RAINFALL"].sel(
    LATITUDE=slice(18.542, 19.442),
    LONGITUDE=slice(74.808, 76.734)
)

# Select June to September 2025
monsoon = beed_rain.sel(
    TIME=slice("2025-06-01", "2025-09-30")
)

# Calculate average rainfall across selected grid cells
daily_average = monsoon.mean(
    dim=["LATITUDE", "LONGITUDE"],
    skipna=True
)

# Calculate total monsoon rainfall
total_rainfall = float(daily_average.sum(skipna=True).values)

print("\nBEED MONSOON RAINFALL - 2025")
print("----------------------------")
print("Grid cells:", beed_rain.sizes["LATITUDE"] * beed_rain.sizes["LONGITUDE"])
print("Monsoon days:", daily_average.count().item())
print("Average daily rainfall:", round(float(daily_average.mean().values), 2), "mm")
print("Monsoon rainfall total:", round(total_rainfall, 2), "mm")

# Save daily rainfall
df = daily_average.to_dataframe(name="Average_Rainfall_mm").reset_index()

df.to_csv(
    "dataset/beed_monsoon_rainfall_2025.csv",
    index=False
)

print("\nBeed rainfall CSV saved successfully!")

ds.close()
