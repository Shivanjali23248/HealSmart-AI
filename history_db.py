import sqlite3
from datetime import datetime


def save_history(disease, symptoms, specialist):
 
    print("History Saved:", disease)

    conn = sqlite3.connect("healsmart.db")

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO history
        (disease, symptoms, specialist, report_date)
        VALUES (?, ?, ?, ?)
    """, (

        disease,
        ", ".join(symptoms),
        specialist,
        datetime.now().strftime("%d-%m-%Y %I:%M %p")

    ))

    conn.commit()

    conn.close()


def get_history():

    conn = sqlite3.connect("healsmart.db")

    conn.row_factory = sqlite3.Row

    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM history
        ORDER BY id DESC
    """)

    records = cur.fetchall()

    conn.close()

    return records