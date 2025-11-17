import csv

# Read WooCommerce CSV and output only specified columns
with open('wc-product-export.csv', 'r', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
    
    # Specify the columns you want
    fieldnames = ['SKU', 'Name', 'Published']
    
    with open('woocommerce_filtered.csv', 'w', newline='', encoding='utf-8') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        
        for row in reader:
            writer.writerow(row)

print("Filtered CSV created: woocommerce_filtered.csv")
print("Columns included: SKU, Name, Published")