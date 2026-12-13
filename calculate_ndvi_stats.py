
import rasterio
import numpy as np

file_path = "dataset/Beed_NDVI_2025.tif"

total_sum = 0
total_pixels = 0
minimum = float("inf")
maximum = float("-inf")

with rasterio.open(file_path) as src:

    for _, window in src.block_windows(1):

        data = src.read(1, window=window)

        valid = data[np.isfinite(data)]

        if valid.size > 0:
            total_sum += np.sum(valid, dtype=np.float64)
            total_pixels += valid.size
            minimum = min(minimum, float(valid.min()))
            maximum = max(maximum, float(valid.max()))

average = total_sum / total_pixels if total_pixels else float("nan")

print("BEED NDVI STATISTICS - 2025")
print("----------------------------")
print("Valid Pixels:", total_pixels)
print("Minimum NDVI:", minimum)
print("Maximum NDVI:", maximum)
print("Average NDVI:", average)
