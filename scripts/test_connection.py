import os
import pyodbc

# ✅ Read sensitive values from environment variables
SQL_SERVER = os.getenv("AZURE_SQL_SERVER")
SQL_DATABASE = os.getenv("AZURE_SQL_DATABASE")
SQL_USERNAME = os.getenv("AZURE_SQL_USERNAME")
SQL_PASSWORD = os.getenv("AZURE_SQL_PASSWORD")

# ❌ Stop immediately if any variable is missing
missing_vars = [
    name for name, value in {
        "AZURE_SQL_SERVER": SQL_SERVER,
        "AZURE_SQL_DATABASE": SQL_DATABASE,
        "AZURE_SQL_USERNAME": SQL_USERNAME,
        "AZURE_SQL_PASSWORD": SQL_PASSWORD,
    }.items() if not value
]

if missing_vars:
    raise ValueError(f"Missing environment variables: {', '.join(missing_vars)}")

# ✅ Build connection string securely
conn_str = (
    "Driver={ODBC Driver 18 for SQL Server};"
    f"Server=tcp:{SQL_SERVER},1433;"
    f"Database={SQL_DATABASE};"
    f"Uid={SQL_USERNAME};"
    f"Pwd={SQL_PASSWORD};"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

try:
    print("Connecting to Azure SQL Database...")
    conn = pyodbc.connect(conn_str)
    print("✅ Connection successful!")
    conn.close()

except Exception as e:
    print("❌ Connection failed!")
    print(e)
