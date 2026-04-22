import openpyxl

wb = openpyxl.load_workbook('ExcelManipulationMillezaBsit2a\plants.xlsx')

ws = wb.active

data = []
for row in ws.iter_rows(min_row=2, values_only=True):
    data.append(row)

print()
print('First 10 records:')
for record in data[:10]:
    print(record)

print()
print('Last 5 records:')
for record in data[-5:]:
    print(record)

print()
print('Data that is not in stock:')
for record in data:
    if record[7].lower() != 'yes':
        print(record)

print()
print('Data in ascending order based on type:')
data_sorted_by_type = sorted(data, key=lambda record: record[3])
for record in data_sorted_by_type:
    print(record)

print()
print('Data in descending order based on category:')
data_sorted_by_category = sorted(data, key=lambda record: record[1], reverse=True)
for record in data_sorted_by_category:
    print(record)

print()
print('Average price per category:')
category_prices = {}
for record in data:
    category = record[1]
    price = record[5]
    if isinstance(price, (int, float)):
        if category not in category_prices:
            category_prices[category] = []
        category_prices[category].append(price)

for category, prices in category_prices.items():
    if prices:
        average_price = sum(prices) / len(prices)
        print(f'{category}: {average_price}')
    else:
        print(f'{category}: No valid prices available')

print()
print('Number of colors per type:')
type_colors = {}
for record in data:
    plant_type = record[3]
    color = record[2]
    if plant_type not in type_colors:
        type_colors[plant_type] = set()
    type_colors[plant_type].add(color)

for plant_type, colors in type_colors.items():
    print(f'{plant_type}: {len(colors)}')