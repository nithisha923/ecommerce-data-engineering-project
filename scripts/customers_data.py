# ===============================================================
#   SHOPSMART E-COMMERCE DATA GENERATOR — CUSTOMERS TABLE
#   Created by: Nithisha Ponnala
#   Description:
#       Generates a synthetic dataset of 1000 customer records
#       using Faker and Python, and saves it as a CSV file.
# ===============================================================

# --- Step 1: Import Required Libraries ---
from faker import Faker
import pandas as pd
import random

# --- Step 2: Initialize Faker Object ---
fake = Faker()

# --- Step 3: Generate Customer Records ---
customers = []  # list to hold all generated records

for i in range(1000):  # generate 1000 customers
    customers.append({
        "CustomerID": i + 1,
        "FirstName": fake.first_name(),
        "LastName": fake.last_name(),
        "Email": fake.email(),
        "Region": random.choice(["East", "West", "North", "South"]),
        "Gender": random.choice(["Male", "Female"]),
        "Age": random.randint(18, 65)
    })

# --- Step 4: Convert to a Pandas DataFrame ---
df = pd.DataFrame(customers)

# --- Step 5: Preview the First Few Rows ---
print("🧾 Preview of generated Customers data:\n")
print(df.head())

# --- Step 6: Save the Dataset to CSV File ---
output_path = "data/Customers.csv"
df.to_csv(output_path, index=False)

print(f"\n✅ Customers dataset (1000 rows) saved successfully at: {output_path}")
