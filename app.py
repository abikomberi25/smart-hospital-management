import os
from flask import Flask, render_template, request
import psycopg2
from dotenv import load_dotenv

# Load variables from .env into the environment
load_dotenv()

app = Flask(__name__)

conn = psycopg2.connect(
   dbname=os.environ.get("DB_NAME"),
   user=os.environ.get("DB_USER"),
   password=os.environ.get("DB_PASSWORD"),
   host=os.environ.get("DB_HOST"),
   port=os.environ.get("DB_PORT")
)

# DASHBOARD
@app.route('/')
def dashboard():
   cur = conn.cursor()
   cur.execute("SELECT COUNT(*) FROM Patient")
   patients = cur.fetchone()[0]

   cur.execute("SELECT COUNT(*) FROM Staff")
   staff = cur.fetchone()[0]

   cur.execute("SELECT COUNT(*) FROM Appointment")
   appointments = cur.fetchone()[0]

   cur.close()

   return render_template("dashboard.html",
                          patients=patients,
                          staff=staff,
                          appointments=appointments)

# PATIENTS
@app.route('/patients')
def patients():
   search = request.args.get('search', '')

   cur = conn.cursor()
   cur.execute("""
       SELECT * FROM Patient
       WHERE Patient_FName ILIKE %s
       ORDER BY Patient_ID
   """, ('%' + search + '%',))

   data = cur.fetchall()
   cur.close()

   return render_template("patients.html", data=data)


# DOCTORS
@app.route('/doctors')
def doctors():
   cur = conn.cursor()
   cur.execute("""
       SELECT d.Doctor_ID, s.Emp_FName, d.Specialization
       FROM Doctor d
       JOIN Staff s ON d.Emp_ID = s.Emp_ID
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("doctors.html", data=data)


# APPOINTMENTS
@app.route('/appointments')
def appointments():
   cur = conn.cursor()
   cur.execute("""
       SELECT p.Patient_FName, d.Specialization, a.Date, a.Time
       FROM Appointment a
       JOIN Patient p ON p.Patient_ID = a.Patient_ID
       JOIN Doctor d ON d.Doctor_ID = a.Doctor_ID
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("appointments.html", data=data)


# BILLS
@app.route('/bills')
def bills():
   cur = conn.cursor()
   cur.execute("""
       SELECT b.Bill_ID, p.Patient_FName, b.Total, b.Remaining_Balance
       FROM Bill b
       JOIN Patient p ON p.Patient_ID = b.Patient_ID
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("bills.html", data=data)

@app.route('/patient/<int:pid>')
def patient_profile(pid):
   cur = conn.cursor()

   # BASIC INFO
   cur.execute("SELECT * FROM Patient WHERE Patient_ID = %s", (pid,))
   patient = cur.fetchone()

   # APPOINTMENTS + DOCTOR
   cur.execute("""
       SELECT d.Specialization, a.Date, a.Time
       FROM Appointment a
       JOIN Doctor d ON a.Doctor_ID = d.Doctor_ID
       WHERE a.Patient_ID = %s
   """, (pid,))
   appointments = cur.fetchall()

   # COUNT VISITS
   cur.execute("SELECT COUNT(*) FROM Appointment WHERE Patient_ID = %s", (pid,))
   visit_count = cur.fetchone()[0]

   # INSURANCE
   cur.execute("SELECT * FROM Insurance WHERE Patient_ID = %s", (pid,))
   insurance = cur.fetchone()

   # EMERGENCY CONTACT
   cur.execute("SELECT * FROM Emergency_Contact WHERE Patient_ID = %s", (pid,))
   contact = cur.fetchone()

   # MEDICAL HISTORY
   cur.execute("SELECT * FROM Medical_History WHERE Patient_ID = %s", (pid,))
   history = cur.fetchone()

   # PRESCRIPTIONS + MEDICINE
   cur.execute("""
       SELECT m.M_Name, pr.Dosage, pr.Date
       FROM Prescription pr
       JOIN Medicine m ON pr.Medicine_ID = m.Medicine_ID
       WHERE pr.Patient_ID = %s
   """, (pid,))
   prescriptions = cur.fetchall()

   # LAB
   cur.execute("""
       SELECT Test_Cost, Date
       FROM Lab_Screening
       WHERE Patient_ID = %s
   """, (pid,))
   labs = cur.fetchall()

   # ROOM
   cur.execute("SELECT * FROM Room WHERE Patient_ID = %s", (pid,))
   room = cur.fetchone()

   # BILL
   cur.execute("SELECT * FROM Bill WHERE Patient_ID = %s", (pid,))
   bills = cur.fetchall()

   cur.close()

   return render_template("patient_profile.html",
       patient=patient,
       appointments=appointments,
       visit_count=visit_count,
       insurance=insurance,
       contact=contact,
       history=history,
       prescriptions=prescriptions,
       labs=labs,
       room=room,
       bills=bills
   )

@app.route('/doctor/<int:did>')
def doctor_profile(did):
   cur = conn.cursor()

   # BASIC + STAFF + DEPARTMENT
   cur.execute("""
       SELECT s.Emp_FName, s.Emp_LName, d.Specialization, dept.Dept_Name
       FROM Doctor d
       JOIN Staff s ON d.Emp_ID = s.Emp_ID
       JOIN Department dept ON d.Dept_ID = dept.Dept_ID
       WHERE d.Doctor_ID = %s
   """, (did,))
   doctor = cur.fetchone()

   # APPOINTMENTS
   cur.execute("""
       SELECT p.Patient_FName, a.Date, a.Time
       FROM Appointment a
       JOIN Patient p ON p.Patient_ID = a.Patient_ID
       WHERE a.Doctor_ID = %s
   """, (did,))
   appointments = cur.fetchall()

   # PATIENT COUNT
   cur.execute("""
       SELECT COUNT(DISTINCT Patient_ID)
       FROM Appointment
       WHERE Doctor_ID = %s
   """, (did,))
   patient_count = cur.fetchone()[0]

   # PRESCRIPTIONS
   cur.execute("""
       SELECT p.Patient_FName, m.M_Name, pr.Dosage
       FROM Prescription pr
       JOIN Patient p ON pr.Patient_ID = p.Patient_ID
       JOIN Medicine m ON pr.Medicine_ID = m.Medicine_ID
       WHERE pr.Doctor_ID = %s
   """, (did,))
   prescriptions = cur.fetchall()

   # LAB TESTS
   cur.execute("""
       SELECT Patient_ID, Test_Cost, Date
       FROM Lab_Screening
       WHERE Doctor_ID = %s
   """, (did,))
   labs = cur.fetchall()

   # PAYROLL
   cur.execute("""
       SELECT Salary, Bonus
       FROM Payroll
       WHERE Emp_ID = (
           SELECT Emp_ID FROM Doctor WHERE Doctor_ID = %s
       )
   """, (did,))
   payroll = cur.fetchone()

   cur.close()

   return render_template("doctor_profile.html",
       doctor=doctor,
       appointments=appointments,
       patient_count=patient_count,
       prescriptions=prescriptions,
       labs=labs,
       payroll=payroll
   )

@app.route('/nurse/<int:nid>')
def nurse_profile(nid):
   cur = conn.cursor()

   # BASIC INFO
   cur.execute("""
       SELECT s.Emp_FName, s.Emp_LName, dept.Dept_Name
       FROM Nurse n
       JOIN Staff s ON n.Emp_ID = s.Emp_ID
       JOIN Department dept ON n.Dept_ID = dept.Dept_ID
       WHERE n.Nurse_ID = %s
   """, (nid,))
   nurse = cur.fetchone()

   # PATIENTS ASSIGNED
   cur.execute("""
       SELECT p.Patient_FName, p.Condition_
       FROM Nurse n
       JOIN Patient p ON n.Patient_ID = p.Patient_ID
       WHERE n.Nurse_ID = %s
   """, (nid,))
   patients = cur.fetchall()

   cur.close()

   return render_template("nurse_profile.html",
       nurse=nurse,
       patients=patients
   )

@app.route('/nurses')
def nurses():
   cur = conn.cursor()
   cur.execute("""
       SELECT n.Nurse_ID, s.Emp_FName, s.Emp_LName
       FROM Nurse n
       JOIN Staff s ON n.Emp_ID = s.Emp_ID
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("nurses.html", data=data)

# 🔹 Prescriptions (MULTI JOIN)
@app.route('/prescriptions')
def prescriptions():
   cur = conn.cursor()
   cur.execute("""
       SELECT p.Patient_FName, m.M_Name, pr.Dosage
       FROM Prescription pr
       JOIN Patient p ON pr.Patient_ID = p.Patient_ID
       JOIN Medicine m ON pr.Medicine_ID = m.Medicine_ID
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("prescriptions.html", data=data)


# 🔹 Departments (RIGHT JOIN + GROUP BY)
@app.route('/departments')
def departments():
   cur = conn.cursor()
   cur.execute("""
       SELECT d.Dept_Name, COUNT(s.Emp_ID)
       FROM Department d
       LEFT JOIN Staff s ON d.Dept_ID = s.Dept_ID
       GROUP BY d.Dept_Name
   """)
   data = cur.fetchall()
   cur.close()
   return render_template("departments.html", data=data)

# 🔹 Top Patients (NESTED QUERY)
@app.route('/top-patients')
def top_patients():
   cur = conn.cursor()
   cur.execute("""
   SELECT Patient_ID, Patient_FName
   FROM Patient
   WHERE Patient_ID IN (
       SELECT Patient_ID
       FROM Bill
       WHERE Total > (SELECT AVG(Total) FROM Bill)
   )
""")
   data = cur.fetchall()
   cur.close()
   return render_template("top_patients.html", data=data)


if __name__ == '__main__':
    app.run(debug=os.environ.get("FLASK_DEBUG", "False") == "True")