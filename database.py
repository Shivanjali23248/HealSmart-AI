import sqlite3

conn = sqlite3.connect("healsmart.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT,

specialization TEXT,

city TEXT,

district TEXT,

experience INTEGER,

fees INTEGER,

rating REAL,

timing TEXT,

image TEXT

)
""")

conn.commit()

conn.close()

print("Doctor Database Created Successfully")

doctor = get_doctor(disease)

cursor.execute(
    "SELECT * FROM doctors WHERE specialization=?",
    (doctor,)
)

doctors = cursor.fetchall()

cursor.execute(
    """
    SELECT *
    FROM doctors
    WHERE specialization=? AND city=?
    """,
    (doctor, city)
)