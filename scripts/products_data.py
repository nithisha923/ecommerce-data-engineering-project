# ===============================================================
#   SHOPSMART E-COMMERCE DATA GENERATOR — PRODUCTS TABLE
#   Created by: Nithisha Ponnala
#   Description:
#       Generates a synthetic dataset of 200 product records
#       with realistic prices, categories, and costs.
# ===============================================================

from faker import Faker
import pandas as pd
import random

fake = Faker()

# --- Step 1: Define product categories ---
categories = ["Electronics", "Clothing", "Home", "Beauty", "Sports"]

# --- Step 2: Generate product records ---
products = []
for i in range(200):
    category = random.choice(categories)
    cost = round(random.uniform(10, 200), 2)
    price = round(cost * random.uniform(1.2, 1.8), 2)

    products.append({
        "ProductID": i + 1,
        "ProductName": f"{fake.word().capitalize()} {category}",
        "Category": category,
        "Cost": cost,
        "Price": price
    })

# --- Step 3: Convert to DataFrame ---
df = pd.DataFrame(products)

# --- Step 4: Preview the data ---
print("🛍️ Preview of generated Products data:\n")
print(df.head())

# --- Step 5: Save to CSV ---
output_path = "data/Products.csv"
df.to_csv(output_path, index=False)

print(f"\n✅ Products dataset (200 rows) saved successfully at: {output_path}")
