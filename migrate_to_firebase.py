import sqlite3
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv
import os

load_dotenv()
cred_path = os.getenv("FIREBASE_CREDENTIALS", "firebase-credentials.json")

print(f"Initializing Firebase with {cred_path}...")
try:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("✅ connected to Firebase Firestore!")
except Exception as e:
    print(f"❌ Failed to connect to Firebase: {e}")
    exit(1)

print("\nConnecting to local SQLite DB...")
try:
    conn = sqlite3.connect("exam_platform.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    print("✅ connected to SQLite!")
except Exception as e:
    print(f"❌ Failed to connect to SQLite: {e}")
    exit(1)

print("\nStarting Migration...")

# Migrate Users
print("\nMigrating Users:")
cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for u in users:
    user_dict = dict(u)
    # Use username as document ID for easier lookup, or we can let Firebase auto-generate
    doc_ref = db.collection('users').document(str(user_dict['id']))
    doc_ref.set(user_dict)
    print(f"  Migrated user: {user_dict['username']}")

# Migrate Exam Attempts
print("\nMigrating Exam Attempts:")
cursor.execute("SELECT * FROM exam_attempts")
attempts = cursor.fetchall()
migrated_count = 0
for a in attempts:
    attempt_dict = dict(a)
    doc_ref = db.collection('exam_attempts').document(str(attempt_dict['id']))
    doc_ref.set(attempt_dict)
    migrated_count += 1
print(f"  Migrated {migrated_count} exam attempts.")

print("\n🎉 Migration Complete!")
conn.close()
