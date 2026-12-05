
# sales_data.py

# Weekly sales data: [Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday]
sales_data = [230, 200, 310, 290, 400, 150, 180]

print(f"Sales data for the week: {sales_data}")


# Function to calculate total sales
def total_sales(data):
    return sum(data)


# Function to calculate average sales
def average_sales(data):
    if len(data) == 0:
        return 0
    return sum(data) / len(data)


# Display analysis results
print(f"Total sales: {total_sales(sales_data)}")
print(f"Average sales: {average_sales(sales_data):.2f}")
