
from pathlib import Path
import xarray as xr

data_folder = Path("dataset")

files = sorted(data_folder.glob("RF25_ind*_rfp25.nc"))

datasets = []

print("Loading rainfall files...")

for file_path in files:
    print("Reading:", file_path.name)

    ds = xr.open_dataset(file_path)

    # Extract approximate Maharashtra region
    maharashtra = ds.where(
        (ds.LATITUDE >= 15.5) &
        (ds.LATITUDE <= 22.2) &
        (ds.LONGITUDE >= 72.5) &
        (ds.LONGITUDE <= 81.0),
        drop=True
    )

    datasets.append(maharashtra)

# Combine all years
combined = xr.concat(datasets, dim="TIME")
combined = combined.sortby("TIME")

# Save combined dataset
output_file = data_folder / "maharashtra_rainfall_2015_2025.nc"

combined.to_netcdf(output_file)

print("\nCOMBINATION SUCCESSFUL!")
print("Total time records:", combined.sizes["TIME"])
print("Latitude points:", combined.sizes["LATITUDE"])
print("Longitude points:", combined.sizes["LONGITUDE"])
print("Start date:", combined.TIME.values[0])
print("End date:", combined.TIME.values[-1])
print("Saved at:", output_file)

combined.close()

for ds in datasets:
    ds.close()
