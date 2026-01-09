import os
from azure.storage.blob import BlobServiceClient

# ✅ Container name (safe to keep in code)
container_name = "ecommerce-data"

# ✅ Read connection string from an environment variable (DO NOT hardcode secrets)
connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")

if not connection_string:
    raise ValueError(
        "Missing environment variable: AZURE_STORAGE_CONNECTION_STRING\n"
        "Set it in your system or terminal before running this script."
    )

try:
    print("Connecting to Azure Blob Storage...")

    # Create a client
    blob_service_client = BlobServiceClient.from_connection_string(connection_string)

    # Connect to the container
    container_client = blob_service_client.get_container_client(container_name)

    # List all blobs in the container
    print("\nBlobs in container:")
    for blob in container_client.list_blobs():
        print(" -", blob.name)

    print("\nConnection successful! 🎉")

except Exception as e:
    print("❌ Error:", e)
