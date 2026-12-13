
import xarray as xr
import numpy as np

file_path = "dataset/maharashtra_rainfall_2015_2025.nc"

ds = xr.open_dataset(file_path)

rainfall = ds["RAINFALL"]

print("DATASET VERIFICATION")
print("--------------------")

print("Dimensions:", dict(ds.sizes))
print("Start date:", str(ds.TIME.values[0]))
print("End date:", str(ds.TIME.values[-1]))

print("\nRAINFALL STATISTICS")
print("Minimum:", float(rainfall.min(skipna=True).values))
print("Maximum:", float(rainfall.max(skipna=True).values))
print("Average:", float(rainfall.mean(skipna=True).values))

total_values = rainfall.size
missing_values = int(rainfall.isnull().sum().values)

print("\nTOTAL VALUES:", total_values)
print("MISSING VALUES:", missing_values)
print("MISSING PERCENTAGE:",
      round((missing_values / total_values) * 100, 2), "%")

print("\nVerification completed!")

ds.close()
