
from pathlib import Path
import xarray as xr

files = list(Path("dataset").glob("*.nc"))

if not files:
    print("No .nc file found in dataset folder.")

else:
    for file_path in files:
        print(f"\nOpening file: {file_path}")

        with xr.open_dataset(file_path) as ds:

            print("\nDataset Information:")
            print(ds)

            rainfall = ds["RAINFALL"]

            print("\nRainfall Attributes:")
            print(rainfall.attrs)

            print("\nMinimum Rainfall:")
            print(float(rainfall.min().values))

            print("\nMaximum Rainfall:")
            print(float(rainfall.max().values))

            print("\nAverage Rainfall:")
            print(float(rainfall.mean().values))

            print("\nMissing Values:")
            print(int(rainfall.isnull().sum().values))

