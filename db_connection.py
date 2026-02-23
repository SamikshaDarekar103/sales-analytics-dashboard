import mysql.connector
from faker import Faker
import random
from datetime import datetime, timedelta

# ---------------- Connect to MySQL ----------------
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Darekar@789",   # <-- change to your MySQL password
    database="sales_analytics"    # <-- change to your database name
)
cursor = connection.cursor()
fake = Faker()

# ---------- Customers ----------
customers = []
for i in range(25):  # 25 customers
    customer = (
        fake.name(),    # customer_name
        fake.email(),   # email
        fake.city()     # city
    )
    customers.append(customer)

# ---------- Products ----------
categories = ["Electronics", "Clothing", "Books", "Home", "Toys"]
products = []
for i in range(12):  # 12 products
    price = round(random.uniform(10, 500), 2)
    product = (
        fake.word().capitalize(),   # product_name
        random.choice(categories),  # category
        price                       # price
    )
    products.append(product)

# ---------- Orders ----------
orders = []
for i in range(150):  # 150 orders
    customer_id = random.randint(1, len(customers))
    product_id = random.randint(1, len(products))
    quantity = random.randint(1, 5)
    price = products[product_id - 1][2]  # get product price from products list
    total_amount = round(quantity * price, 2)
    order_date = (datetime.now() - timedelta(days=random.randint(1, 365))).strftime("%Y-%m-%d")
    order = (
        customer_id,
        product_id,
        order_date,
        quantity,
        total_amount
    )
    orders.append(order)

# ---------------- Insert Data ----------------
# Customers
customer_query = "INSERT INTO Customers (customer_name, email, city) VALUES (%s, %s, %s)"
cursor.executemany(customer_query, customers)

# Products
product_query = "INSERT INTO Products (product_name, category, price) VALUES (%s, %s, %s)"
cursor.executemany(product_query, products)

# Orders
order_query = "INSERT INTO Orders (customer_id, product_id, order_date, quantity, total_amount) VALUES (%s, %s, %s, %s, %s)"
cursor.executemany(order_query, orders)

# ---------------- Commit & Close ----------------
connection.commit()  # save changes
cursor.close()
connection.close()

print("Data generated and inserted successfully!")

