import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "sales_data.csv"
DB_PATH = BASE_DIR / "backend" / "insightiq.db"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS customers_dim (
    customer_id TEXT PRIMARY KEY,
    city TEXT,
    segment TEXT
)
""")

customers = [
    ("CUST1", "Delhi", "Retail"),
    ("CUST2", "Bengaluru", "Retail"),
    ("CUST3", "Kolkata", "SMB"),
    ("CUST4", "Jaipur", "Retail"),
]
cur.executemany(
    "INSERT OR IGNORE INTO customers_dim (customer_id, city, segment) VALUES (?, ?, ?)",
    customers,
)

df = pd.read_csv(CSV_PATH)
df.to_sql("sales_orders", conn, if_exists="replace", index=False)

conn.commit()
conn.close()
print("Database ban gaya:", DB_PATH)