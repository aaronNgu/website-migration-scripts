import csv
import openpyxl

# Load Odoo products from XLSX into a dictionary keyed by SKU
odoo_products = {}
wb = openpyxl.load_workbook('odoo-products-all.xlsx')
sheet = wb.active

# Get headers from first row
headers = [cell.value for cell in sheet[1]]
sku_col_index = headers.index('Internal Reference')  # Find the SKU column

# Read all rows
for row in sheet.iter_rows(min_row=2, values_only=True):
    sku = row[sku_col_index]
    if sku:  # only add if SKU exists
        # Store the whole row as a dict for reference
        odoo_products[str(sku).strip()] = dict(zip(headers, row))

print(f"Loaded {len(odoo_products)} Odoo products with SKUs")

# Check each WooCommerce product
missing_products = []
existing_products = []

with open('wc-product-export.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        woo_sku = row['SKU'].strip() if row.get('SKU') else ''  # adjust column name if needed
        
        if not woo_sku:
            print(f"WARNING: No SKU for {row.get('Name', 'Unknown')}")
            missing_products.append(row)
        elif woo_sku in odoo_products:
            existing_products.append(row)
            odoo_name = odoo_products[woo_sku].get('Name', 'Unknown')
            print(f"EXISTS: {woo_sku} - WC: {row.get('Name')} | Odoo: {odoo_name}")
        else:
            missing_products.append(row)
            print(f"MISSING: {woo_sku} - {row.get('Name')}")

# Export missing products to new CSV with only specified columns
if missing_products:
    with open('products_to_migrate.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['SKU', 'Name', 'Published', "In stock?"]
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(missing_products)

print(f"\n=== SUMMARY ===")
print(f"Total WooCommerce products: {len(existing_products) + len(missing_products)}")
print(f"Already in Odoo: {len(existing_products)}")
print(f"Need to migrate: {len(missing_products)}")
print(f"\nMissing products saved to: products_to_migrate.csv")