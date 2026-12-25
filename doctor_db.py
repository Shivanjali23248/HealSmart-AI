import sqlite3

def get_doctors(specialization):

    conn = sqlite3.connect("healsmart.db")

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM doctors WHERE specialization=?",

        (specialization,)

    )

    doctors = cursor.fetchall()

    conn.close()

    return doctors