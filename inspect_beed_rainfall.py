
import xarray as xr

file_path = "dataset/maharashtra_rainfall_2015_2025.nc"

ds = xr.open_dataset(file_path)

print("\nRAINFALL DATASET DETAILS")
print("------------------------")

print("Dimensions:", ds.dims)
print("Variables:", list(ds.data_vars))

print("\nLatitude range:")
print(float(ds["LATITUDE"].min()), "to", float(ds["LATITUDE"].max()))

print("\nLongitude range:")
print(float(ds["LONGITUDE"].min()), "to", float(ds["LONGITUDE"].max()))

print("\nDate range:")
print(str(ds["TIME"].min().values))
print(str(ds["TIME"].max().values))

ds.close()
