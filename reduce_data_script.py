import pandas as pd

input_csv = "parcels_new_stl.csv"
output_csv = "parcels_new_stl_reduced.txt"

keep_columns = [
    "HANDLE", "UPDATED", "SITADDR", "OWNERNAME", "OWNERNAME2", "OWNERADDR", "OWNERCITY", "OWNERSTATE", "OWNERCNTRY", "OWNERZIP", "OWNERGROUP", "NUMUNITS", "VACANTLAND", "ASMTLAND",
    "ASMTIMPROV", "ASMTTOTAL", "LANDAREA", "CITYBLOCK", "PARCEL", "ASRPARCEL"
]

df = pd.read_csv(input_csv, usecols=lambda x: x in keep_columns)

df.to_csv(output_csv, index=False)

print("successfully reduced file")