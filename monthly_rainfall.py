
import xarray as xr
import pandas as pd

file_path = "dataset/RF25_ind2025_rfp25.nc"

with xr.open_dataset(file_path) as ds:

    # Extract approximate Maharashtra region
    rainfall = ds["RAINFALL"].sel(
        LATITUDE=slice(15.5, 22.2),
        LONGITUDE=slice(72.5, 81.0)
    )

    # Calculate daily average across available grid cells
    daily_average = rainfall.mean(
        dim=["LATITUDE", "LONGITUDE"],
        skipna=True
    )

    # Count valid grid cells each day
    valid_cells = rainfall.notnull().sum(
        dim=["LATITUDE", "LONGITUDE"]
    )

    # Calculate monthly rainfall
    monthly_rainfall = daily_average.resample(
        TIME="MS"
    ).sum(skipna=True)

    # Count days with valid rainfall observations
    valid_days = daily_average.notnull().resample(
        TIME="MS"
    ).sum()

    # Create monthly summary
    df = pd.DataFrame({
        "month": monthly_rainfall.TIME.values,
        "average_rainfall_mm": monthly_rainfall.values,
        "valid_days": valid_days.values
    })

    df["month"] = pd.to_datetime(df["month"]).dt.strftime("%B")

    print("\nMONTHLY RAINFALL SUMMARY")
    print("------------------------")
    print(df.to_string(index=False))

    # Save results
    df.to_csv(
        "dataset/maharashtra_monthly_rainfall_2025.csv",
        index=False
    )

    print("\nMonthly rainfall CSV saved successfully!")
