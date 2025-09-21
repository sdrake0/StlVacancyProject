import geopandas as gpd
import pandas as pd

shp = gpd.read_file(r"C:/ValueProject/ValueProject/prcl.shp")
csv = pd.read_csv(r"C:/ValueProject/st_louis_data/stl_data_final")

shp["HANDLE"] = shp["HANDLE"].astype(str).str.strip()
csv["HANDLE"] = csv["HANDLE"].astype(str).str.strip()

merged = shp.merge(csv, on="HANDLE")

merged.to_file("stl_parcels_final.shp")

