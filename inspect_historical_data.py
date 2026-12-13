
from pathlib import Path
import xarray as xr

files = sorted(Path("dataset").glob("*.nc"))

print("TOTAL NETCDF FILES:", len(files))

for file_path in files:
    print("\n------------------------------")
    print("FILE:", file_path.name)

    try:
        with xr.open_dataset(file_path) as ds:
            print("Dimensions:", dict(ds.sizes))
            print("Variables:", list(ds.data_vars))

            if "TIME" in ds.coords:
                print("Start date:", str(ds.TIME.values[0]))
                print("End date:", str(ds.TIME.values[-1]))

            if "RAINFALL" in ds:
                print("Rainfall units:",
                      ds["RAINFALL"].attrs.get("units", "Unknown"))

            print("Status: Successfully opened")

    except Exception as e:
        print("Error:", e)
