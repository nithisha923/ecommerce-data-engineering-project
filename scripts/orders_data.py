# ===============================================================
#   SHOPSMART E-COMMERCE DATA GENERATOR — ORDERS TABLE
#   Created by: Nithisha Ponnala
#   Description:
#       Generates synthetic customer orders linking to Customers.csv
#       with realistic dates, payment methods, and total amounts.
# ===============================================================

from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

# --- Step 1: Load existing Customers dataset ---
customers_df = pd.read_csv("data/Customers.csv")

# --- Step 2: Initialize Faker ---
fake = Faker()

# --- Step 3: Generate Orders ---
orders = []
for i in range(5000):  # generating 5000 orders
    cust_id = random.choice(customers_df["CustomerID"].tolist())
    order_date = fake.date_between(start_date="-1y", end_date="today")
    payment_method = random.choice(["Credit Card", "PayPal", "Cash", "UPI", "Debit Card"])
    total_amount = round(random.uniform(20, 500), 2)

    orders.append({
        "OrderID": i + 1,
        "CustomerID": cust_id,
        "OrderDate": order_date,
        "PaymentMethod": payment_method,
        "TotalAmount": total_amount
    })

# --- Step 4: Convert to DataFrame ---
df = pd.DataFrame(orders)

# --- Step 5: Preview the data ---
print("🧾 Preview of generated Orders data:\n")
print(df.head())

# --- Step 6: Save to CSV ---
output_path = "data/Orders.csv"
df.to_csv(output_path, index=False)

print(f"\n✅ Orders dataset (5000 rows) saved successfully at: {output_path}")
