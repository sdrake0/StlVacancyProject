from dbfread import DBF
import csv

dbf_file = DBF('par.dbf')

with open('parcels_new_stl.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(dbf_file.field_names)
    for record in dbf_file:
        writer.writerow(record.values())