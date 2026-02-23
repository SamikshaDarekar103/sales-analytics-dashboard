import mysql.connector
import csv

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Darekar@789",
    database="sales_analytics"
)

cursor = connection.cursor()
query = "SELECT SUM(total_amount) FROM orders"
cursor.execute(query)

result = cursor.fetchone()
print("Total Revenue:", result[0])

query = """
SELECT c.customer_name, SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_name
ORDER BY total_spent DESC
LIMIT 5
"""
cursor.execute(query)
results = cursor.fetchall()

with open("top_customers.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Customer Name", "Total Spent"])
    writer.writerows(results)

print("Top customers exported to CSV!")
print("\nTop 5 Customers:")
for row in results:
    print(row[0], "->", row[1])

query = """
SELECT p.product_name, SUM(o.total_amount) AS revenue
FROM products p
JOIN orders o ON p.product_id = o.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 1
"""

cursor.execute(query)
result = cursor.fetchone()

print("\nBest Selling Product:")
print(result[0], "->", result[1])

import matplotlib.pyplot as plt
cursor.execute("""
SELECT MONTH(order_date), SUM(total_amount)
FROM orders
GROUP BY MONTH(order_date)
ORDER BY MONTH(order_date)
""")

data = cursor.fetchall()
with open("monthly_sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Month", "Revenue"])
    writer.writerows(data)

print("Monthly sales exported to CSV!")

months = []
revenue = []

for row in data:
    months.append(row[0])
    revenue.append(row[1])

plt.plot(months, revenue)
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Sales Trend")
plt.show()

cursor.close()
connection.close()