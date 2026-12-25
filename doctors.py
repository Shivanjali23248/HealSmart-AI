import requests

def get_nearby_doctors(city, specialist):

    doctor_db = {

        "Cardiologist": [
            {
                "name":"Dr. Rahul Sharma",
                "speciality":"Cardiologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Ruby Hall Clinic",
                "fees":"₹700",
                "photo":"doctor19.png",
                "map":"https://maps.google.com/?q=Ruby+Hall+Clinic+Pune"
            },
            {
                "name":"Dr. Priya Kulkarni",
                "speciality":"Cardiologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Jehangir Hospital",
                "fees":"₹800",
                "photo":"doctor1.png",
                "map":"https://maps.google.com/?q=Jehangir+Hospital+Pune"
            },
            {
                "name":"Dr. Amit Deshmukh",
                "speciality":"Cardiologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Sahyadri Super Speciality Hospital",
                "fees":"₹900",
                "photo":"doctor5.png",
                "map":"https://maps.google.com/?q=Sahyadri+Hospital+Pune"
            }
        ],

        "Gastroenterologist":[
            {
                "name":"Dr. Sandeep Patil",
                "speciality":"Gastroenterologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Deenanath Mangeshkar Hospital",
                "fees":"₹900",
                "photo":"doctor7.png",
                "map":"https://maps.google.com/?q=Deenanath+Hospital+Pune"
            },
            {
                "name":"Dr. Neha Joshi",
                "speciality":"Gastroenterologist",
                "rating":"4.7",
                "city":city,
                "hospital":"Apollo Clinic",
                "fees":"₹850",
                "photo":"doctor2.png",
                "map":"https://maps.google.com/?q=Apollo+Clinic+Pune"
            },
            {
                "name":"Dr. Vivek Shah",
                "speciality":"Gastroenterologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Manipal Hospital",
                "fees":"₹1000",
                "photo":"doctor8.png",
                "map":"https://maps.google.com/?q=Manipal+Hospital+Pune"
            }
        ],

        "Dermatologist":[
            {
                "name":"Dr. Sneha Mehta",
                "speciality":"Dermatologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Skin World Clinic",
                "fees":"₹700",
                "photo":"doctor12.png",
                "map":"https://maps.google.com/?q=Skin+World+Clinic+Pune"
            },
            {
                "name":"Dr. Rohan Kulkarni",
                "speciality":"Dermatologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Oliva Skin Clinic",
                "fees":"₹800",
                "photo":"doctor16.png",
                "map":"https://maps.google.com/?q=Oliva+Skin+Clinic+Pune"
            }
        ],

        "Neurologist":[
            {
                "name":"Dr. Kiran Bhosale",
                "speciality":"Neurologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Sahyadri Hospital",
                "fees":"₹1200",
                "photo":"doctor13.png",
                "map":"https://maps.google.com/?q=Sahyadri+Hospital+Pune"
            },
            {
                "name":"Dr. Nikhil Rao",
                "speciality":"Neurologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Ruby Hall Clinic",
                "fees":"₹1300",
                "photo":"doctor10.png",
                "map":"https://maps.google.com/?q=Ruby+Hall+Clinic+Pune"
            }
        ],

        "Pulmonologist":[
            {
                "name":"Dr. Ashish Kulkarni",
                "speciality":"Pulmonologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Chest Care Centre",
                "fees":"₹900",
                "photo":"doctor11.png",
                "map":"https://maps.google.com/?q=Chest+Care+Centre+Pune"
            },
            {
                "name":"Dr. Prakash Jadhav",
                "speciality":"Pulmonologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Jehangir Hospital",
                "fees":"₹950",
                "photo":"doctor9.png",
                "map":"https://maps.google.com/?q=Jehangir+Hospital+Pune"
            }
        ],

        "Urologist":[
            {
                "name":"Dr. Ketan Pai",
                "speciality":"Urologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Urology Clinic",
                "fees":"₹900",
                "photo":"doctor18.png",
                "map":"https://maps.google.com/?q=Urology+Clinic+Pune"
            },
            {
                "name":"Dr. Gulhane",
                "speciality":"Urologist",
                "rating":"4.9",
                "city":city,
                "hospital":"Usha Urology Centre",
                "fees":"₹850",
                "photo":"doctor15.png",
                "map":"https://maps.google.com/?q=Usha+Urology+Centre+Pune"
            }
        ],

        "Orthopedic":[
            {
                "name":"Dr. Ajay Patwardhan",
                "speciality":"Orthopedic",
                "rating":"4.9",
                "city":city,
                "hospital":"Sancheti Hospital",
                "fees":"₹1000",
                "photo":"doctor15.png",
                "map":"https://maps.google.com/?q=Sancheti+Hospital+Pune"
            }
        ],

        "Endocrinologist":[
            {
                "name":"Dr. Meenal Joshi",
                "speciality":"Endocrinologist",
                "rating":"4.8",
                "city":city,
                "hospital":"Apollo Clinic",
                "fees":"₹900",
                "photo":"doctor14.png",
                "map":"https://maps.google.com/?q=Apollo+Clinic+Pune"
            }
        ],

        "General Physician":[
            {
                "name":"Dr. Anil Patil",
                "speciality":"General Physician",
                "rating":"4.8",
                "city":city,
                "hospital":"Noble Hospital",
                "fees":"₹600",
                "photo":"doctor4.png",
                "map":"https://maps.google.com/?q=Noble+Hospital+Pune"
            },
            {
                "name":"Dr. Kavita Shah",
                "speciality":"General Physician",
                "rating":"4.7",
                "city":city,
                "hospital":"Columbia Asia Hospital",
                "fees":"₹700",
                "photo":"doctor6.png",
                "map":"https://maps.google.com/?q=Columbia+Asia+Hospital+Pune"
            }
        ],

        "Hepatologist":[
    {
        "name":"Dr. Avinash Bhondve",
        "speciality":"Hepatologist",
        "rating":"4.9",
        "city":city,
        "hospital":"Liver Care Centre",
        "fees":"₹1200",
        "photo":"doctor19.png",
        "map":"https://maps.google.com/?q=Liver+Care+Centre+Pune"
    },
    {
        "name":"Dr. Nita Pawar",
        "speciality":"Hepatologist",
        "rating":"4.8",
        "city":city,
        "hospital":"Apollo Liver Clinic",
        "fees":"₹1000",
        "photo":"doctor13.png",
        "map":"https://maps.google.com/?q=Apollo+Liver+Clinic+Pune"
    }
],

    }

    return doctor_db.get(specialist, doctor_db["General Physician"])