# migrate_add_columns.py
import sqlite3
import os
import sys

# Use provided path or default to instance/requests.db
if len(sys.argv) > 1:
    DB_PATH = sys.argv[1]
else:
    DB_PATH = os.path.join(os.path.dirname(__file__), "instance", "requests.db")

print("Target DB path:", DB_PATH)

if not os.path.exists(DB_PATH):
    print("Database file not found:", DB_PATH)
    raise SystemExit(1)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

def add_column_if_missing(table, column_def, col_name):
    cur.execute(f"PRAGMA table_info({table})")
    cols = [r[1] for r in cur.fetchall()]
    if col_name in cols:
        print(f"Column '{col_name}' already exists in {table}.")
        return
    try:
        cur.execute(f"ALTER TABLE {table} ADD COLUMN {column_def}")
        print(f"Added column: {col_name}")
    except Exception as e:
        print(f"Could not add column {col_name}: {e}")

add_column_if_missing("service_request", "loan_amount TEXT", "loan_amount")
add_column_if_missing("service_request", "commitment_fee TEXT", "commitment_fee")

conn.commit()
conn.close()
print("Migration complete for", DB_PATH)
