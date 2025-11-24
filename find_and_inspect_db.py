# find_and_inspect_db.py
import os
import sqlite3

root = os.path.abspath(os.path.dirname(__file__))
found = []

for dirpath, dirnames, filenames in os.walk(root):
    for fn in filenames:
        if fn.endswith(".db") or fn.endswith(".sqlite") or fn == "requests.db":
            found.append(os.path.join(dirpath, fn))

if not found:
    print("No .db/.sqlite files found under:", root)
    raise SystemExit(0)

print("Found DB files:")
for p in found:
    print(" -", p)

# Inspect the service_request table for the first DB found (if it exists)
p = found[0]
print("\nInspecting table 'service_request' in:", p)
try:
    conn = sqlite3.connect(p)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(service_request)")
    cols = cur.fetchall()
    if not cols:
        print("Table 'service_request' not found in this DB.")
    else:
        print("Columns in service_request:")
        for c in cols:
            print("  ", c)
    conn.close()
except Exception as e:
    print("Error inspecting DB:", e)
