import sqlite3

conn = sqlite3.connect("healsmart.db")

cursor = conn.cursor()

doctors = [

("Dr. Rahul Sharma","Cardiologist","Pune","Pune",15,700,4.9,"9 AM - 5 PM","doctor1.jpg"),

("Dr. Priya Patel","Dermatologist","Mumbai","Mumbai",10,600,4.8,"10 AM - 6 PM","doctor2.jpg"),

("Dr. Amit Desai","Orthopedic","Nagpur","Nagpur",18,800,4.9,"11 AM - 7 PM","doctor3.jpg"),

("Dr. Neha Kulkarni","General Physician","Satara","Satara",12,500,4.7,"9 AM - 3 PM","doctor4.jpg"),

("Dr. Akash Joshi","Pulmonologist","Nashik","Nashik",14,650,4.8,"8 AM - 2 PM","doctor5.jpg"),

("Dr. Sneha Patil","Neurologist","Kolhapur","Kolhapur",20,1000,5.0,"10 AM - 4 PM","doctor6.jpg"),

("Dr. Vivek Shah","Endocrinologist","Pune","Pune",17,900,4.9,"9 AM - 6 PM","doctor7.jpg"),

("Dr. Rohan Kulkarni","Gastroenterologist","Solapur","Solapur",16,850,4.8,"11 AM - 5 PM","doctor8.jpg")

]

cursor.executemany("""

INSERT INTO doctors(

name,

specialization,

city,

district,

experience,

fees,

rating,

timing,

image

)

VALUES(?,?,?,?,?,?,?,?,?)

""", doctors)

conn.commit()

conn.close()

print("Doctors Added Successfully")