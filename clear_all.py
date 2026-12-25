import os
import sqlite3

# Saglya folder madhe .db file shodh
for root, dirs, files in os.walk("."):
    for file in files:
        if file.endswith(".db"):
            db_path = os.path.join(root, file)
            print(f"Checking: {db_path}")
            try:
                conn = sqlite3.connect(db_path)
                cur = conn.cursor()
                # Table ahe ka check kar
                cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='history'")
                if cur.fetchone():
                    cur.execute("DELETE FROM history")
                    conn.commit()
                    print(f"✅ CLEARED: {db_path} -> history table empty keli")
                    # Count check
                    cur.execute("SELECT COUNT(*) FROM history")
                    print(f"   Ata count: {cur.fetchone()[0]}")
                conn.close()
            except Exception as e:
                print(f"Error in {db_path}: {e}")

print("\n=== DONE - Aata Flask restart kar ===")