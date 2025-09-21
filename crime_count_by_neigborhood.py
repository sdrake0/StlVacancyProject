import arcpy

neighborhoods = r"C:\ValueProject\ValueProject\ValueProject.gdb\Neighborhoods"
crimes = r"C:\ValueProject\ValueProject\ValueProject.gdb\crimelast12_XYTableToPoint"
output = r"C:\ValueProject\ValueProject\ValueProject.gdb\Neighborhoods_With_Crime"
typeoutput =

arcpy.management.CopyFeatures(neighborhoods, output)

arcpy.analysis.SpatialJoin(
    target_features=output,
    join_features=crimes,
    out_features=output +  "_joined",
    join_operation="JOIN_ONE_TO_ONE",
    join_type="KEEP_ALL",
    match_option="INTERSECT",
)

arcpy.management.AddField(output + "_joined", "Crime_Count", "LONG")

arcpy.management.CalculateField(
    in_table=output + "_joined",
    field="Crime_Count"
    expression="!Join_Count!"
    expression_type="PYTHON3"
)

