import sqlite3
import os

db_path = r"C:\Users\MYPC\OneDrive\Desktop\HealSmart_AI_Final 4\healsmart.db"

# Force delete
try:
    conn = sqlite3.connect(db_path)
    conn.execute("DELETE FROM history")
    conn.commit()
    # VACUUM kar - OneDrive la kalel file badlala ahe
    conn.execute("VACUUM")
    conn.close()
    print("✅ History cleared from:", db_path)
except Exception as e:
    print(e)

# Dusra possible path
db_path2 = r"C:\Users\MYPC\OneDrive\Desktop\HealSmart_AI_Final 4\instance\healsmart.db"
if os.path.exists(db_path2):
    conn = sqlite3.connect(db_path2)
    conn.execute("DELETE FROM history")
    conn.commit()
    conn.execute("VACUUM")
    conn.close()
    print("✅ Cleared instance DB also")