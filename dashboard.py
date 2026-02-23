import streamlit as st
import mysql.connector
import pandas as pd

from db_config import DB_CONFIG

connection = mysql.connector.connect(**DB_CONFIG)

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Darekar@789",
    database="sales_analytics"
)

monthly_query = """
SELECT MONTH(order_date) as month, SUM(total_amount) as revenue
FROM orders
GROUP BY MONTH(order_date)
ORDER BY MONTH(order_date)
"""

monthly_data = pd.read_sql(monthly_query, connection)


st.title(" Sales Analytics Dashboard")
st.sidebar.header("Filters")

selected_month = st.sidebar.selectbox(
    "Select Month",
    options=list(range(1, 13)),
    format_func=lambda x: f"Month {x}"
)

st.subheader("Monthly Sales Trend")
st.line_chart(monthly_data.set_index("month"))

# Top 5 Customers
top_customers_query = f"""
SELECT c.customer_name, SUM(o.total_amount) as total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE MONTH(o.order_date) = {selected_month}
GROUP BY c.customer_name
ORDER BY total_spent DESC
LIMIT 5
"""

top_customers_df = pd.read_sql(top_customers_query, connection)

st.subheader("🏆 Top 5 Customers")
st.bar_chart(top_customers_df.set_index("customer_name"))

# Top 5 Products
top_products_query = """
SELECT p.product_name, SUM(o.total_amount) as revenue
FROM products p
JOIN orders o ON p.product_id = o.product_id
GROUP BY p.product_name
ORDER BY revenue DESC
LIMIT 5
"""

top_products_df = pd.read_sql(top_products_query, connection)
st.subheader(" Top 5 Products")
st.bar_chart(top_products_df.set_index("product_name"))

# Category-wise Revenue
category_query = """
SELECT p.category, SUM(o.total_amount) as revenue
FROM products p
JOIN orders o ON p.product_id = o.product_id
GROUP BY p.category
ORDER BY revenue DESC
"""
category_df = pd.read_sql(category_query, connection)
st.subheader(" Revenue by Category")
st.bar_chart(category_df.set_index("category"))

connection.close()