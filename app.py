from flask import Flask, render_template, request
from predict import predict_disease
from disease_info import get_description, get_precautions
import joblib
import os
import io
import sqlite3
from flask import flash
from datetime import datetime
from risk import calculate_risk
from doctor_db import get_doctors
from doctors import get_nearby_doctors
from threading import Timer
from flask import jsonify
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from flask import send_file
import requests # for Ollama
from flask import session, redirect
from flask import session
from itsdangerous import URLSafeTimedSerializer
from flask import Flask, render_template, request, redirect, url_for, flash
from itsdangerous import URLSafeTimedSerializer
import sqlite3
from werkzeug.security import generate_password_hash

SYSTEM_PROMPT = """You are Mind-Bot, Mental Wellness Assistant. Always answer in clean format. Use Heading, Bold words, Bullet points. Give short points. Do not give long paragraph."""

app = Flask(__name__)
app.config['SECRET_KEY'] = 'healsmart-secret-key-2026'
serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

app.secret_key = "healsmart123"


def init_db():
    conn = sqlite3.connect("healsmart.db")
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT,
        email TEXT UNIQUE,
        phone TEXT,
        password TEXT
    )
    """)

    # History table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_email TEXT,
        symptoms TEXT,
        disease TEXT,
        report TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

init_db()

# Load and CLEAN features
features = joblib.load("features.pkl")
features = [f for f in features if not str(f).startswith('Unnamed')]
features = list(dict.fromkeys(features))

import requests

# Tujhe donhi model - jo available asel to chalel
OLLAMA_MODELS = ["phi3:mini", "llama3.2:3b", "llama3.2", "llama3"]

def ask_ollama(prompt):
    for model_name in OLLAMA_MODELS:
        try:
            print(f"Trying Ollama model: {model_name}")
            res = requests.post(
                'http://localhost:11434/api/chat',
                json={
                    "model": model_name,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": prompt}
                    ],
                    "stream": False
                },
                timeout=60
            )
            res.raise_for_status()
            data = res.json()
            response_text = data.get("message", {}).get("content", "")
            if response_text:
                print(f"Success with {model_name}")
                return response_text
        except Exception as e:
            print(f"{model_name} failed: {e}")
            continue # pudhcha model try kar
    
    # Sagla fail jhala tar
    return "Ollama not running. Open terminal and run 'ollama serve' first."

# --- Tujha Mind-Bot Route ---

@app.route("/get-mind-response", methods=["POST"])
def get_mind_response():
    try:
        data = request.get_json()
        print(f"Frontend varun aalay: {data}")
        user_msg = data.get("message", "")
        reply = ask_ollama(user_msg)
        return jsonify({"response": reply})
    except Exception as e:
        print(f"ROUTE ERROR: {e}")
        return jsonify({"response": f"Server Error: {e}"})

@app.route("/report", methods=["GET"])
def report():

    symptoms = request.args.getlist("symptoms")
    if not symptoms:
        return redirect("/symptom-analysis")

    disease = predict_disease(symptoms)

    email = session.get("email") or session.get("user_email") or "guest@gmail.com"

    symptom_text = ", ".join(symptoms)
    report_text = f"Predicted Disease: {disease}"

    # --- DB LOCK FIX + PRIVACY FIX ---
    conn = None
    try:
        # timeout=10 aani WAL mode mule lock error yenar nahi
        conn = sqlite3.connect("healsmart.db", timeout=10, check_same_thread=False)
        conn.execute("PRAGMA journal_mode=WAL;")
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                user_email TEXT,
                symptoms TEXT,
                disease TEXT,
                report TEXT
            )
        """)

        cursor.execute("""
        INSERT INTO history
        (user_email, symptoms, disease, report, created_at)
        VALUES (?,?,?,?,?)
        """, (
        email,
        symptom_text,
        disease,
        report_text,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
    except Exception as e:
        print(f"DB Insert Error (report will still show): {e}")
    finally:
        if conn:
            try:
                conn.close()
            except:
                pass

    doctor = get_doctor(disease)
    risk, level, color = calculate_risk(symptoms, disease)
    description = get_description(disease)
    precautions = get_precautions(disease)

    print("REPORT DISEASE =", disease, "| USER =", email)

    return render_template(
        "report.html",
        disease=disease,
        doctor=doctor,
        description=description,
        precautions=precautions,
        symptoms=symptoms,
        risk=risk,
        level=level,
        color=color
    )

@app.route("/consult-doctor")
def consult_doctor():
    disease = request.args.get("disease")
    city = request.args.get("city", "Pune")
    specialist = get_doctor(disease)
    doctors = get_nearby_doctors(city, specialist)
    return render_template(
        "consult_doctor.html",
        disease=disease,
        specialist=specialist,
        city=city,
        doctors=doctors
    )
def chat():

    data = request.get_json()

    message = data["message"]

    ai_reply = ask_ollama(
        f"You are HealSmart AI. Answer this health question:\n{message}"
    )

    return jsonify({
        "reply": ai_reply
    })

# -----------------------------
# Login Page
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("healsmart.db")
        conn.row_factory = sqlite3.Row

        print(os.path.abspath("healsmart.db"))

        cursor = conn.cursor()

        # =========================
        # CHECK ADMIN
        # =========================

        cursor.execute(
            "SELECT * FROM admin WHERE email=? AND password=?",
            (email, password)
        )

        admin = cursor.fetchone()

        if admin:

            session.clear()

            session["admin"] = email

            conn.close()

            return redirect("/admin-dashboard")

        # =========================
        # CHECK USER
        # =========================

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            # IMPORTANT
            # Save the user's database ID
            session.clear()
            session["user_id"] = user["id"]
            session["email"] = user["email"]

            return redirect("/dashboard")

        # =========================
        # INVALID LOGIN
        # =========================

        return render_template(
            "login.html",
            error="Invalid Email or Password"
        )

    return render_template("login.html")


@app.route("/admin-dashboard")
def admin_dashboard():
    if "admin" not in session:
        return redirect("/")

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM doctors")
    total_doctors = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM history")
    total_reports = cursor.fetchone()[0]

    cursor.execute("SELECT disease, COUNT(*) as count FROM history GROUP BY disease ORDER BY count DESC LIMIT 5")
    rows = cursor.fetchall()

    # Python list banvu
    disease_names = [r['disease'] for r in rows]
    disease_counts = [r['count'] for r in rows]

    cursor.execute("SELECT fullname,email FROM users ORDER BY id DESC LIMIT 5")
    users = cursor.fetchall()

    conn.close()

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_doctors=total_doctors,
        total_reports=total_reports,
        total_history=total_reports,
        users=users,
        disease_names=disease_names,
        disease_counts=disease_counts
    )


@app.route("/admin-users")
def admin_users():

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, fullname, email, phone
        FROM users
        ORDER BY id ASC
    """)

    users = cursor.fetchall()
    print(users)

    conn.close()

    return render_template(
        "admin_users.html",
        users=users
    )  
@app.route('/admin-users/delete/<int:user_id>')
def delete_user(user_id):
    conn = sqlite3.connect('healsmart.db')
    conn.execute("DELETE FROM users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    return redirect('/admin-users')  

@app.route("/admin-doctors")
def admin_doctors():

    if "admin" not in session:
        return redirect("/")

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM doctors
        ORDER BY id ASC
    """)

    doctors = cursor.fetchall()

    conn.close()

    return render_template(
        "admin_doctors.html",
        doctors=doctors
    )   

@app.route("/view-doctor/<int:doctor_id>")
def view_doctor(doctor_id):

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM doctors WHERE id=?",
        (doctor_id,)
    )

    doctor = cursor.fetchone()

    conn.close()

    return render_template(
        "view_doctor.html",
        doctor=doctor
    )

@app.route("/delete-doctor/<int:doctor_id>")
def delete_doctor(doctor_id):

    conn = sqlite3.connect("healsmart.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM doctors WHERE id=?",
        (doctor_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/admin-doctors")    

@app.route("/edit-doctor/<int:id>", methods=["GET", "POST"])
def edit_doctor(id):

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if request.method == "POST":

        cursor.execute("""
        UPDATE doctors
        SET
            name=?,
            specialization=?,
            city=?,
            hospital=?,
            experience=?,
            fees=?,
            rating=?,
            timing=?,
            image=?
        WHERE id=?
        """, (

            request.form["name"],
            request.form["specialization"],
            request.form["city"],
            request.form["hospital"],
            request.form["experience"],
            request.form["fees"],
            request.form["rating"],
            request.form["timing"],
            request.form["image"],
            id

        ))

        conn.commit()
        conn.close()

        return redirect("/admin-doctors")

    cursor.execute("SELECT * FROM doctors WHERE id=?", (id,))
    doctor = cursor.fetchone()

    conn.close()

    return render_template("edit_doctor.html", doctor=doctor)

@app.route("/admin-history")
def admin_history():

    if "admin" not in session:
        return redirect("/")

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            history.id,
            users.fullname AS patient_name,
            history.disease,
            history.symptoms,
            history.created_at,
            history.report
        FROM history
        LEFT JOIN users
            ON history.user_email = users.email
        ORDER BY history.id ASC
    """)

    history = cursor.fetchall()

    conn.close()

    return render_template(
        "admin_history.html",
        history=history
    )
# -----------------------------
# Register Page
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        conn = sqlite3.connect("healsmart.db")
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT,
            email TEXT UNIQUE,
            phone TEXT,
            password TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_email TEXT,
            symptoms TEXT,
            disease TEXT,
            report TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        try:
            cursor.execute("""
            INSERT INTO users(fullname,email,phone,password)
            VALUES(?,?,?,?)
            """, (fullname, email, phone, password))

            conn.commit()

        except sqlite3.IntegrityError:
            conn.close()
            return render_template(
                "register.html",
                error="Email already registered. Please login or use another email."
            )

        conn.close()
        return redirect("/")

    return render_template("register.html")

@app.route("/delete-history/<int:history_id>")
def delete_history(history_id):

    if "admin" not in session:
        return redirect("/")

    conn = sqlite3.connect("healsmart.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM history WHERE id = ?",
        (history_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/admin-history")    
    
@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    conn = sqlite3.connect("healsmart.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE id = ?
    """, (user_id,))

    user = cursor.fetchone()

    conn.close()

    if user is None:
        session.clear()
        return redirect("/")

    return render_template(
        "profile.html",
        user=user
    )
# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    if "email" not in session:
        return redirect("/")

    return render_template("dashboard.html")
# -----------------------------
# Symptom Analysis
# -----------------------------
@app.route("/symptom-analysis")
def symptom_analysis():

    display_symptoms = [

    "itching",
    "skin_rash",
    "continuous_sneezing",
    "shivering",
    "chills",
    "joint_pain",
    "stomach_pain",
    "acidity",
    "vomiting",
    "burning_micturition",
    "fatigue",
    "weight_gain",
    "weight_loss",
    "anxiety",
    "mood_swings",
    "restlessness",
    "high_fever",
    "breathlessness",
    "sweating",
    "dehydration",
    "headache",
    "yellowish_skin",
    "yellow_urine",
    "yellowing_of_eyes",
    "dark_urine",
    "nausea",
    "loss_of_appetite",
    "back_pain",
    "neck_pain",
    "chest_pain",
    "abdominal_pain",
    "belly_pain",
    "constipation",
    "diarrhoea",
    "cough",
    "phlegm",
    "runny_nose",
    "sore_throat",
    "congestion",
    "mild_fever",
    "muscle_pain",
    "muscle_weakness",
    "weakness_in_limbs",
    "dizziness",
    "loss_of_balance",
    "blurred_and_distorted_vision",
    "pain_behind_the_eyes",
    "loss_of_smell",
    "swollen_legs",
    "swelling_of_stomach",
    "fast_heart_rate",
    "obesity",
    "cramps",
    "knee_pain",
    "hip_joint_pain",
    "stiff_neck",
    "drying_and_tingling_lips",
    "continuous_feel_of_urine",
    "bladder_discomfort",
    "patches_in_throat",
    "internal_itching"

]

    return render_template(
        "symptom_analysis.html",
        symptoms=sorted(display_symptoms)
    )


# -----------------------------
# Forgot Password
# -----------------------------
@app.route('/forgot-password', methods=['GET','POST'])
def forgot_password():
    reset_link = None
    if request.method == 'POST':
        email = request.form['email']
        conn = sqlite3.connect('healsmart.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cur.fetchone()
        conn.close()
        if user:
            token = serializer.dumps(email, salt='password-reset')
            reset_link = url_for('reset_password', token=token, _external=True)
            print(f"RESET LINK FOR {email}: {reset_link}")
        else:
            flash('Email not found!', 'error')
    return render_template('forgot_password.html', reset_link=reset_link)

@app.route('/reset-password/<token>', methods=['GET','POST'])
def reset_password(token):
    try:
        email = serializer.loads(token, salt='password-reset', max_age=1800) # 30 min
    except:
        flash('Reset link expired or invalid!', 'error')
        return redirect('/forgot-password')
    
    if request.method == 'POST':
        pwd = request.form['password']
        confirm = request.form['confirm_password']
        if pwd != confirm:
            flash('Passwords do not match!', 'error')
            return render_template('reset_password.html')
        
        # TUZYA DB PRAMANE PLAIN SAVE KARTOY - HASH NAHI
        conn = sqlite3.connect('healsmart.db')
        cur = conn.cursor()
        cur.execute("UPDATE users SET password=? WHERE email=?", (pwd, email))
        conn.commit()
        conn.close()
        
        print(f"PASSWORD RESET FOR {email} -> {pwd}")
        flash('Password reset successful! Login now.', 'success')
        return redirect('/')
    
    return render_template('reset_password.html')
# -----------------------------
# AI Report
# -----------------------------
def get_doctor(disease):

    doctor_map = {

        "Fungal infection": "Dermatologist",
        "Allergy": "Allergist",
        "GERD": "Gastroenterologist",
        "Chronic cholestasis": "Gastroenterologist",
        "Drug Reaction": "General Physician",
        "Peptic ulcer disease": "Gastroenterologist",
        "AIDS": "Infectious Disease Specialist",
        "Diabetes": "Endocrinologist",
        "Gastroenteritis": "Gastroenterologist",
        "Bronchial Asthma": "Pulmonologist",
        "Hypertension": "Cardiologist",
        "Migraine": "Neurologist",
        "Cervical spondylosis": "Orthopedic",
        "Paralysis (brain hemorrhage)": "Neurologist",
        "Jaundice": "Hepatologist",
        "Malaria": "General Physician",
        "Chicken pox": "General Physician",
        "Dengue": "General Physician",
        "Typhoid": "General Physician",
        "Hepatitis A": "Hepatologist",
        "Hepatitis B": "Hepatologist",
        "Hepatitis C": "Hepatologist",
        "Hepatitis D": "Hepatologist",
        "Hepatitis E": "Hepatologist",
        "Tuberculosis": "Pulmonologist",
        "Common Cold": "General Physician",
        "Pneumonia": "Pulmonologist",
        "Heart attack": "Cardiologist",
        "Hypothyroidism": "Endocrinologist",
        "Hyperthyroidism": "Endocrinologist",
        "Hypoglycemia": "Endocrinologist",
        "Urinary tract infection": "Urologist",
        "Dimorphic hemorrhoids(piles)": "General Surgeon",
        "Acne": "Dermatologist",
        "Psoriasis": "Dermatologist",
        "Impetigo": "Dermatologist",
        "Osteoarthritis": "Orthopedic",
        "Arthritis": "Rheumatologist",
        "Varicose veins": "Vascular Surgeon",
        "Alcoholic hepatitis": "Hepatologist",
        "Vertigo (Paroxysmal Positional Vertigo)": "ENT Specialist"
    }

    return doctor_map.get(disease, "General Physician")



# -----------------------------
# AI Consultation
# -----------------------------
@app.route("/consultation")
def consultation():

    disease = request.args.get("disease")

    print("CONSULTATION DISEASE =", disease)

    symptoms = request.args.getlist("symptoms")

    doctor = get_doctor(disease)

    description = get_description(disease)

    precautions = get_precautions(disease)

    return render_template(
        "consultation.html",
        disease=disease,
        doctor=doctor,
        description=description,
        precautions=precautions,
        symptoms=symptoms
    )

@app.route("/risk-meter")
def risk_meter():

    disease = request.args.get("disease", "Unknown")
    symptoms = request.args.getlist("symptoms") # <-- he add kela

    risk_data = {
        "Heart attack": (95, "High", "#e53935"),
        "Stroke": (92, "High", "#e53935"),
        "Pneumonia": (80, "High", "#ff9800"),
        "Tuberculosis": (78, "High", "#ff9800"),
        "Diabetes": (65, "Medium", "#ff9800"),
        "Hypertension": (60, "Medium", "#ff9800"),
        "Migraine": (35, "Low", "#4caf50"),
        "Common Cold": (15, "Low", "#4caf50"),
        "Typhoid": (70, "Medium", "#ff9800"),
        "Dengue": (75, "High", "#ff9800"),
        "Malaria": (70, "Medium", "#ff9800"),
    }

    risk, level, color = risk_data.get(
        disease.strip() if disease else "Unknown",
        (40, "Moderate", "#2196f3")
    )

    return render_template(
        "risk_meter.html",
        disease=disease,
        risk=risk,
        level=level,
        color=color,
        symptoms=symptoms # <-- template la pathavla
    )
# -----------------------------
# Mind Bot
# -----------------------------
@app.route("/mind-bot")
def mind_bot():
    print("Mind-Bot page opened")
    return render_template("mindbot.html")

def ask_ollama(prompt):
    try:
        print(f"Ollama la pathvatoy: {prompt[:50]}")
        res = requests.post('http://localhost:11434/api/chat', json={
            "model": "llama3.2:3b",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }, timeout=90)
        print(f"Ollama status: {res.status_code}")
        data = res.json()
        print(f"Ollama reply: {data}")
        return data.get("message", {}).get("content", "Empty response from Ollama")
    except Exception as e:
        print(f"OLLAMA ERROR FULL: {e}")
        return f"Ollama Error: {e}"

def get_db_path():
    base = os.path.dirname(os.path.abspath(__file__))
    paths = [os.path.join(base, "healsmart.db"), os.path.join(base, "instance", "healsmart.db")]
    for p in paths:
        if os.path.exists(p):
            return p
    return paths[0]

@app.route("/history")
def history():
    # 1. Login check
    if "email" not in session and "user_email" not in session:
        return redirect("/login")
    
    # 2. Fakt login kelelya user cha email
    logged_email = session.get("email") or session.get("user_email")
    print(f"Logged in user: {logged_email}")

    # IST Timezone - FUNCTION CHYA AAT MADHECH THEV
    from datetime import datetime, timezone, timedelta
    IST = timezone(timedelta(hours=5, minutes=30))

    DB_PATH = get_db_path()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # 3. Privacy Fix - Fakt tyach user cha data
    cursor.execute("""
        SELECT id, created_at, user_email, disease, symptoms
        FROM history
        WHERE user_email = ?
        ORDER BY id DESC
    """, (logged_email,))

    rows = cursor.fetchall()
    conn.close()

    records = []
    for row in rows:
        raw_time = row["created_at"]
        try:
            # Juna format 2026-11-01 15:30:45
            dt = datetime.strptime(raw_time, "%Y-%m-%d %H:%M:%S")
            formatted = dt.strftime("%Y-%m-%d %I:%M %p")
        except:
            try:
                # Navin format 2026-11-01 03:10 PM
                dt = datetime.strptime(raw_time, "%Y-%m-%d %I:%M %p")
                formatted = dt.strftime("%Y-%m-%d %I:%M %p")
            except:
                formatted = raw_time

        # He append for loop chya AAT pahije, except chya baher
        records.append({
            "id": row["id"],
            "created_at": formatted,
            "user_email": row["user_email"],
            "disease": row["disease"],
            "symptoms": row["symptoms"],
            "specialist": get_doctor(row["disease"])
        })

    return render_template("history.html", records=records, user_email=logged_email)
@app.route("/diet")
def diet():

    return render_template("diet.html")

@app.route("/bmi", methods=["GET", "POST"])
def bmi():

    bmi = None
    status = ""

    if request.method == "POST":

        weight = float(request.form["weight"])
        height = float(request.form["height"]) / 100

        bmi = round(weight / (height * height), 1)

        if bmi < 18.5:
            status = "Underweight"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Overweight"
        else:
            status = "Obese"

    return render_template(
        "bmi.html",
        bmi=bmi,
        status=status
    )    

@app.route("/download-report")
def download_report():
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from io import BytesIO
    from flask import send_file

    disease = request.args.get("disease", "Unknown")
    symptoms = request.args.getlist("symptoms")
    doctor = request.args.get("doctor", "General Physician")

    print(f"Disease: {disease}")
    print(f"Symptoms: {symptoms}")

    precautions = get_precautions(disease)
    description = get_description(disease)

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(f"<b>HealSmart AI - Health Report</b>", styles["Title"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph(f"<b>Disease:</b> {disease}", styles["Normal"]))
    story.append(Paragraph(f"<b>Symptoms:</b> {', '.join(symptoms)}", styles["Normal"]))
    story.append(Paragraph(f"<b>Recommended Doctor:</b> {doctor}", styles["Normal"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph(f"<b>Description:</b> {description}", styles["Normal"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Precautions:</b>", styles["Normal"]))

    for p in precautions:
        # FIX - str(p) kela mhanun float error yenar nahi
        story.append(Paragraph("• " + str(p), styles["Normal"]))

    doc.build(story)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"{disease}_report.pdf",
        mimetype="application/pdf"
    )
@app.route("/firstaid")
def firstaid():
    return render_template("firstaid.html")

@app.route("/emergency")
def emergency():
    return render_template("emergency.html")  

@app.route("/logout")
def logout():

    if "user_id" not in session:
        return redirect("/")

    return render_template("logout.html")


@app.route("/confirm-logout")
def confirm_logout():

    session.clear()

    flash("Logged out successfully!", "success")

    return redirect("/")
    
@app.route("/admin-logout")
def admin_logout():

    if "admin" not in session:
        return redirect("/")

    return render_template("admin_logout.html")    

@app.route("/confirm-admin-logout")
def confirm_admin_logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect("/")
# -----------------------------
# Open Browser Automatically
# -----------------------------
def open_browser():
    os.system("start http://127.0.0.1:5000")


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=False)



