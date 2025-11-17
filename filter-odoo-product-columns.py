import openpyxl
import csv

# Read Odoo XLSX and output only specified columns
wb = openpyxl.load_workbook('odoo-product.xlsx')
sheet = wb.active

# Get headers from first row
headers = [cell.value for cell in sheet[1]]

# Specify the columns you want (using Odoo's column names)
fieldnames = ['Internal Reference', 'Name']  # Add more column names if needed

# Find the column indices for the fields we want
col_indices = []
for field in fieldnames:
    if field in headers:
        col_indices.append(headers.index(field))
    else:
        print(f"Warning: Column '{field}' not found in Odoo export")

# Write to CSV with only specified columns
with open('odoo_filtered.csv', 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    
    # Write header
    writer.writerow(fieldnames)
    
    # Write data rows
    for row in sheet.iter_rows(min_row=2, values_only=True):
        filtered_row = [row[i] for i in col_indices]
        writer.writerow(filtered_row)

print("Filtered CSV created: odoo_filtered.csv")
print(f"Columns included: {', '.join(fieldnames)}")