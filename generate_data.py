from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
customers = []
for i in range(25):  
    customer = {
        "name": fake.name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "address": fake.address().replace("\n", ", ")
    }
    customers.append(customer)

# Products 
products = []
categories = ["Electronics", "Clothing", "Books", "Home", "Toys"]
for i in range(12): 
    product = {
        "name": fake.word().capitalize(),
        "category": random.choice(categories),
        "price": round(random.uniform(10, 500), 2), 
        "stock": random.randint(10, 100)
    }
    products.append(product)

# Orders 
orders = []
for i in range(150): 
    order = {
        "customer_id": random.randint(1, len(customers)),  
        "product_id": random.randint(1, len(products)),   
        "quantity": random.randint(1, 5),
        "order_date": (datetime.now() - timedelta(days=random.randint(1, 365))).strftime("%Y-%m-%d")
    }
    orders.append(order)

print("Sample Customers:", customers[:3])
print("Sample Products:", products[:3])
print("Sample Orders:", orders[:3])
