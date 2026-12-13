
import pandas as pd
import numpy as np
import rasterio
from rasterio.windows import from_bounds

# Input files
rainfall_file = "dataset/beed_rainfall_anomaly_2025.csv"
ndvi_file = "dataset/Beed_NDVI_2025.tif"

# Load rainfall grid data
rainfall_df = pd.read_csv(rainfall_file)

ndvi_values = []

with rasterio.open(ndvi_file) as src:

    print("Processing rainfall grid cells with satellite NDVI...")

    for _, row in rainfall_df.iterrows():

        lat = row["LATITUDE"]
        lon = row["LONGITUDE"]

        # Approximate 0.25-degree rainfall grid-cell area
        west = lon - 0.125
        east = lon + 0.125
        south = lat - 0.125
        north = lat + 0.125

        window = from_bounds(
            west, south, east, north,
            transform=src.transform
        )

        window = window.round_offsets().round_lengths()

        data = src.read(1, window=window, masked=True)

        valid = np.asarray(data.compressed(), dtype=float)
        valid = valid[np.isfinite(valid)]

        if len(valid) > 0:
            average_ndvi = float(np.mean(valid))
        else:
            average_ndvi = np.nan

        ndvi_values.append(average_ndvi)

# Add NDVI values to rainfall data
rainfall_df["Average_NDVI"] = ndvi_values

# Save combined dataset
output_file = "dataset/beed_combined_stress_assessment_2025.csv"

rainfall_df.to_csv(output_file, index=False)

print("\nBEED COMBINED AGRICULTURAL ASSESSMENT")
print("-------------------------------------")
print(rainfall_df.to_string(index=False))

print("\nValid NDVI grid cells:", rainfall_df["Average_NDVI"].notna().sum())
print("Overall average NDVI:", round(rainfall_df["Average_NDVI"].mean(), 4))

print("\nCombined dataset saved:", output_file)
