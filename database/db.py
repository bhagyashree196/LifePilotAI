# database/db.py

from google.cloud import firestore
from google.oauth2 import service_account

# 🔹 Load service account manually
credentials = service_account.Credentials.from_service_account_file(
    "service_account.json"
)

# 🔹 Connect Firestore with explicit credentials
db = firestore.Client(credentials=credentials)


def save(collection: str, data: dict):
    try:
        db.collection(collection).add(data)
        print(f"✅ Saved in {collection}: {data}")
    except Exception as e:
        print("❌ Error saving data:", e)


def get_all(collection: str):
    try:
        docs = db.collection(collection).stream()
        data = [doc.to_dict() for doc in docs]

        print(f"📦 Data from {collection}: {data}")

        return data
    except Exception as e:
        print("❌ Error fetching data:", e)
        return []