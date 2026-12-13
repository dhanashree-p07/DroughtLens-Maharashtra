
import rasterio
import numpy as np
import pandas as pd

file_path = "dataset/Beed_NDVI_2025.tif"

categories = {
    "Water / Non-vegetated": 0,
    "Very Low Greenness": 0,
    "Low Greenness": 0,
    "Moderate Greenness": 0,
    "High Greenness": 0
}

with rasterio.open(file_path) as src:

    for _, window in src.block_windows(1):

        data = src.read(1, window=window)
        valid = data[np.isfinite(data)]

        categories["Water / Non-vegetated"] += int(np.sum(valid < 0))
        categories["Very Low Greenness"] += int(np.sum((valid >= 0) & (valid < 0.2)))
        categories["Low Greenness"] += int(np.sum((valid >= 0.2) & (valid < 0.4)))
        categories["Moderate Greenness"] += int(np.sum((valid >= 0.4) & (valid < 0.6)))
        categories["High Greenness"] += int(np.sum(valid >= 0.6))

total = sum(categories.values())

df = pd.DataFrame([
    {
        "Vegetation Category": category,
        "Pixel Count": count,
        "Percentage": round(count / total * 100, 2)
    }
    for category, count in categories.items()
])

print("\nBEED VEGETATION CLASSIFICATION - 2025")
print(df.to_string(index=False))

df.to_csv(
    "dataset/beed_vegetation_classification.csv",
    index=False
)

print("\nClassification CSV saved successfully!")
