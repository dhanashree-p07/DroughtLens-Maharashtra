
import rasterio

file_path = "dataset/Beed_NDVI_2025.tif"

with rasterio.open(file_path) as src:
    print("NDVI SATELLITE IMAGE DETAILS")
    print("----------------------------")
    print("Width:", src.width)
    print("Height:", src.height)
    print("Bands:", src.count)
    print("Coordinate System:", src.crs)
    print("Resolution:", src.res)
    print("Data Type:", src.dtypes)
    print("No Data Value:", src.nodata)
    print("Bounds:", src.bounds)
