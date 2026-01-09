# ===============================================================
#   SHOPSMART E-COMMERCE DATA GENERATOR — ORDER DETAILS TABLE
#   Created by: Nithisha Ponnala
#   Description:
#       Generates detailed line items linking Orders and Products.
# ===============================================================

import pandas as pd
import random

# --- Step 1: Load Orders and Products datasets ---
orders_df = pd.read_csv("data/Orders.csv")
products_df = pd.read_csv("data/Products.csv")

# --- Step 2: Generate Order Details ---
order_details = []
id_counter = 1

for _, order in orders_df.iterrows():
    # Each order will have 1–4 products
    num_items = random.randint(1, 4)

    for _ in range(num_items):
        product = products_df.sample(1).iloc[0]  # pick a random product
        qty = random.randint(1, 3)
        discount = random.choice([0, 5, 10])
        line_total = round(qty * product["Price"] * (1 - discount / 100), 2)

        order_details.append({
            "OrderDetailID": id_counter,
            "OrderID": order["OrderID"],
            "ProductID": product["ProductID"],
            "Quantity": qty,
            "Discount": discount,
            "LineTotal": line_total
        })

        id_counter += 1

# --- Step 3: Convert to DataFrame ---
df = pd.DataFrame(order_details)

# --- Step 4: Preview the data ---
print("📦 Preview of generated OrderDetails data:\n")
print(df.head())

# --- Step 5: Save to CSV ---
output_path = "data/OrderDetails.csv"
df.to_csv(output_path, index=False)

print(f"\n✅ OrderDetails dataset ({len(df)} rows) saved successfully at: {output_path}")
