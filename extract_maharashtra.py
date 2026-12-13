
import xarray as xr

# Open the rainfall dataset
file_path = "dataset/RF25_ind2025_rfp25.nc"

with xr.open_dataset(file_path) as ds:

    # Extract approximate Maharashtra region
    maharashtra = ds["RAINFALL"].sel(
        LATITUDE=slice(15.5, 22.2),
        LONGITUDE=slice(72.5, 81.0)
    )

    # Calculate missing and valid values
    total_values = maharashtra.size
    missing_values = int(maharashtra.isnull().sum().values)
    valid_values = total_values - missing_values

    print("MAHARASHTRA RAINFALL DATA")
    print("-------------------------")

    print("Dimensions:", dict(maharashtra.sizes))
    print("Total values:", total_values)
    print("Valid values:", valid_values)
    print("Missing values:", missing_values)

    if valid_values > 0:
        print("Missing percentage:",
              round(missing_values / total_values * 100, 2), "%")

        print("Minimum rainfall:",
              float(maharashtra.min().values), "mm")

        print("Maximum rainfall:",
              float(maharashtra.max().values), "mm")

        print("Average rainfall:",
              float(maharashtra.mean().values), "mm")

    # Convert to a table
    df = maharashtra.to_dataframe(
        name="rainfall_mm"
    ).reset_index()

    # Save extracted data
    output_file = "dataset/maharashtra_rainfall_bbox_2025.csv"
    df.to_csv(output_file, index=False)

    print("\nCSV file saved successfully!")
    print("Location:", output_file)
