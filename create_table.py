import sqlite3

conn = sqlite3.connect("healhsmart.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS health_reports (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    email TEXT,

    patient_name TEXT,

    age INTEGER,

    gender TEXT,

    report_date TEXT,

    symptoms TEXT,

    predicted_disease TEXT,

    doctor_specialist TEXT,

    risk_level TEXT,

    bmi REAL,

    bmi_status TEXT,

    diet_plan TEXT,

    precautions TEXT,

    ai_advice TEXT

)
""")

conn.commit()
conn.close()

print("Health Reports Table Created Successfully")