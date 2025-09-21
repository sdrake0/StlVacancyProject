import pandas as pd

keep_csv = pd.read_csv("parcels_new_stl_reduced.txt")
add_csv = pd.read_csv("stl_parcels.txt", encoding="latin1")[["AsrParcelId","AsdLand","AsdImprove","AsdTotal","PriorAsdLand","PriorAsdImprove","PriorAsdTotal"]]

merged = pd.merge(keep_csv, add_csv, left_on="ASRPARCEL", right_on="AsrParcelId", how="left")

merged.to_csv("stl_data_final", index=False)