import csv

input_file = "stock.csv"
output_file = "restock_report.csv"

restock_items = []

try:
    with open(input_file, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                item = row["Item Name"]
                quantity = int(row["Current Quantity"])
                threshold = int(row["Reorder Threshold"])

                if quantity < threshold:

                    if quantity <= threshold * 0.25:
                        priority = "Critical"
                    else:
                        priority = "Low"

                    reorder_qty = threshold - quantity

                    restock_items.append({
                        "Item Name": item,
                        "Current Quantity": quantity,
                        "Threshold": threshold,
                        "Priority": priority,
                        "Suggested Reorder": reorder_qty
                    })

            except (ValueError, KeyError):
                print("Skipped invalid row:", row)

except FileNotFoundError:
    print("stock.csv not found.")
    exit()
print('')
print("\n-RESTOCK REPORT-\n")
print('')
if not restock_items:
    print("All items are sufficiently stocked.")
else:
    for item in restock_items:
        print(f"""
Item: {item['Item Name']}
Current Quantity: {item['Current Quantity']}
Threshold: {item['Threshold']}
Priority: {item['Priority']}
Suggested Reorder: {item['Suggested Reorder']}

""")

with open(output_file, "w", newline="") as file:
    fields = [
        "Item Name",
        "Current Quantity",
        "Threshold",
        "Priority",
        "Suggested Reorder"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(restock_items)

print(f"CSV report saved as '{output_file}'")
print('')
print("\n--EMAIL ALERT --\n")
print('')
print("Subject: Restock Needed Alert\n")

if restock_items:
    print("The following items need restocking:\n")
    for item in restock_items:
        print(f"- {item['Item Name']} ({item['Priority']})")
else:
    print("No items require restocking today.")