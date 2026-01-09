# E-commerce Data Engineering Project (Azure + Power BI)

## Overview
This project demonstrates an end-to-end cloud data engineering workflow using a synthetic e-commerce dataset generated with Python (Faker). The pipeline stores raw CSV files in Azure Blob Storage, loads structured data into Azure SQL Database, and connects Power BI for analytics and reporting.

## Architecture
Python (Faker data generation)
→ CSV files (raw)
→ Azure Blob Storage (data lake layer)
→ Azure SQL Database (structured storage)
→ Power BI (dashboarding & insights)

## Dataset
The project includes four relational tables:
- Customers
- Products
- Orders
- OrderDetails

## Tech Stack
- Python (pandas, Faker)
- Azure Blob Storage
- Azure SQL Database
- Power BI
- Git/GitHub

## Project Structure
ecommerce-data-engineering-project/
├── data/
│ ├── raw/
│ └── processed/
├── notebooks/
├── scripts/
├── powerbi/
└── README.md

markdown
Copy code

## How to Run (Local)
1. Create and activate a virtual environment
2. Install dependencies:
   pip install -r requirements.txt
3. Run scripts in `scripts/` to generate/load data (as applicable)

