
import rasterio
import matplotlib.pyplot as plt
import numpy as np

file_path = "dataset/Beed_NDVI_2025.tif"

with rasterio.open(file_path) as src:
    data = src.read(
        1,
        out_shape=(1000, 1000),
        masked=True
    )

plt.figure(figsize=(10, 7))

plt.imshow(
    data,
    cmap="RdYlGn",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="NDVI Value")
plt.title("Beed District Vegetation Health - 2025")
plt.axis("off")

plt.savefig(
    "dashboard/beed_ndvi_map.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

print("NDVI map saved successfully!")
