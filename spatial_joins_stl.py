import arcpy

arcpy.env.overwriteOutput = True

arcpy.FeatureClassToFeatureClass_conversion(r"C:\ValueProject\st_louis_data\Neighborhoods\Neighborhoods.shp", r"C:\ValueProject\ValueProject\ValueProject.gdb", "Neighborhoods")
arcpy.FeatureClassToFeatureClass_conversion(r"C:\ValueProject\st_louis_data\stl_parcels_final.shp", r"C:\ValueProject\ValueProject\ValueProject.gdb", "Parcels")

arcpy.env.workspace = r"C:\ValueProject\ValueProject\ValueProject.gdb"

neighborhoods_fc = r"C:\ValueProject\ValueProject\ValueProject.gdb\Neighborhoods"
parcels_fc = r"C:\ValueProject\ValueProject\ValueProject.gdb\Parcels"

print(arcpy.Exists(neighborhoods_fc))
print(arcpy.ListFeatureClasses())

arcpy.management.AddFields(neighborhoods_fc, [["avg_assessed", "DOUBLE"], ["pct_vacant", "DOUBLE"]])

with arcpy.da.UpdateCursor(neighborhoods_fc, ["OID@", "avg_assessed", "pct_vacant"]) as cursor:
    for row in cursor:
        with arcpy.da.SearchCursor(neighborhoods_fc, ["SHAPE@"], f"OBJECTID = {row[0]}") as geom_cursor:
            neighborhood_geom = next(geom_cursor)[0]

        assessed_vals = 0
        assessed_count = 0
        vacant_count = 0
        total_count = 0

        with arcpy.da.SearchCursor(parcels_fc, ["AsdTotal", "VACANTLAND", "SHAPE@"]) as cursor2:
            for row2 in cursor2:
                if neighborhood_geom.contains(row2[2]):
                    if row2[0] is not None and row2[0] > 0:
                        assessed_vals += row2[0]
                        assessed_count += 1
                    if row2[1] is not None:
                        total_count += 1
                        if row2[1].upper() == "Y":
                            vacant_count += 1

        avg_assessed = assessed_vals / assessed_count if assessed_count > 0 else 0
        pct_vacant = (100 * vacant_count / total_count) if total_count > 0 else 0

        print(pct_vacant)

        row[1] = avg_assessed
        row[2] = pct_vacant
        cursor.updateRow(row)

arcpy.management.ClearSelection("Parcels")

