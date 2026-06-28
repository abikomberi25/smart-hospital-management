# 🏥 Smart Hospital Resource Management System

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?logo=postgresql&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A relational database system for hospital resource management, built on a fully normalized PostgreSQL schema and served through a Flask web interface. The system consolidates patient records, staff information, appointments, billing, and clinical data into a single, query-driven platform.

🔗 **Live Demo:** [Add your deployed link here once hosted, e.g. on Render/Railway](#)

## ⭐ Overview

| | |
|---|---|
| 🗃️ **Schema** | 15 normalized tables, verified through 1NF–BCNF |
| 📊 **Dataset** | 280+ records for realistic end-to-end testing |
| ⚙️ **Automation** | Database trigger and stored functions encapsulating business logic |
| 🔗 **Querying** | Multi-table joins, nested subqueries, and indexing |
| 🖥️ **Interface** | Flask + Jinja2 GUI — no direct SQL access required |

## 📑 Table of Contents

- [Project Motivation](#-project-motivation)
- [Features](#-features)
- [Database Design](#-database-design)
- [ER Diagram](#%EF%B8%8F-er-diagram)
- [Tech Stack](#%EF%B8%8F-tech-stack)
- [Project Structure](#-project-structure)
- [Setup & Installation](#%EF%B8%8F-setup--installation)
- [Key SQL Implementations](#-key-sql-implementations)
- [Screenshots](#%EF%B8%8F-screenshots)
- [Challenges Faced](#-challenges-faced)
- [Learning Outcomes](#-learning-outcomes)
- [Roadmap](#-roadmap)
- [Author](#%EF%B8%8F-author)
- [License](#-license)

## 📌 Project Motivation

Hospitals generate a large volume of interconnected data — patient records, staff schedules, appointments, prescriptions, lab results, billing, and insurance — that is often spread across disconnected systems. This fragmentation makes it difficult to maintain a single, reliable source of truth for patient history and operational oversight.

This project addresses that problem by consolidating hospital data into one normalized PostgreSQL database and exposing it through a lightweight web interface, removing the need for direct SQL access. The initial concept drew on general hospital management system principles and was extended with an independently designed schema, normalization analysis, database-level automation, and a Flask front-end.

## ✨ Features

| Module | Description |
|---|---|
| 📊 Dashboard | Real-time counts of patients, staff, and appointments |
| 🧍 Patient Directory | Search patients by name and access individual profiles |
| 🗂️ Patient Profile | Consolidated view of appointments, insurance, emergency contacts, medical history, prescriptions, lab tests, room assignment, and billing |
| 👨‍⚕️ Doctor Directory & Profile | Searchable directory with specialization, linked to patients handled, prescriptions issued, lab involvement, and payroll |
| 👩‍⚕️ Nurse Directory & Profile | Department-wise nurse listing with assigned patients |
| 📅 Appointments | Consolidated view of scheduled appointments across patients and doctors |
| 💵 Billing | Per-patient billing summary with total and outstanding balance |
| 💊 Prescriptions | Cross-referenced view of patients, medicines, and dosages |
| 🏢 Departments | Staff distribution across departments |
| 🔥 Top Patients | Patients with billing above the average, identified via a nested query |

## 🧱 Database Design

- **15 normalized tables**: Patient, Staff, Doctor, Nurse, Department, Appointment, Prescription, Medicine, Bill, Insurance, Lab_Screening, Emergency_Contact, Medical_History, Room, Payroll
- Schema verified through **1NF → 5NF / BCNF**, eliminating redundancy and insertion/update/deletion anomalies
- Referential integrity enforced through PRIMARY KEY, FOREIGN KEY, CHECK, UNIQUE, and DEFAULT constraints
- **280+ records** populated across all tables to support realistic querying and testing

### SQL Capabilities Demonstrated

- INNER, LEFT, RIGHT, and multi-table JOINs
- Nested subqueries (e.g., patients with above-average billing)
- Indexing for query optimization
- A database trigger and reusable stored functions encapsulating recurring business logic

## 🗺️ ER Diagram

![ER Diagram](docs/er-diagram.png)

The schema follows Crow's Foot notation, with an ISA hierarchy in which `Staff` is the supertype for `Doctor` and `Nurse`. Core relationships include:

- Patient ↔ Appointment (1:N), Appointment → Doctor (N:1)
- Patient ↔ Bill (1:N), Bill → Insurance (N:1)
- Patient ↔ Insurance (1:1)
- Doctor ↔ Prescription (1:N), Prescription → Medicine (N:1)
- Department ↔ Staff (1:N)

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Database | PostgreSQL 15+ |
| Backend | Python (Flask) |
| Database Driver | psycopg2 |
| Frontend | HTML5, CSS3, Jinja2 templates, vanilla JavaScript |

## 📂 Project Structure

```
smart-hospital-management/
│
├── app.py                       # Flask application — routes and SQL queries
│
├── templates/
│   ├── base.html                 # Shared sidebar layout
│   ├── dashboard.html             # Patient/staff/appointment summary
│   ├── patients.html               # Searchable patient directory
│   ├── patient_profile.html         # Consolidated patient record
│   ├── doctors.html                  # Doctor directory with live search
│   ├── doctor_profile.html            # Doctor's patients, prescriptions, payroll
│   ├── nurses.html                     # Nurse directory
│   ├── nurse_profile.html               # Nurse's assigned patients
│   ├── appointments.html                 # Scheduled appointments
│   ├── bills.html                         # Billing overview
│   ├── prescriptions.html                  # Patient–medicine–dosage view
│   ├── departments.html                     # Staff distribution by department
│   └── top_patients.html                     # Above-average billing patients
│
├── static/
│   ├── style.css                # Layout, cards, tables, transitions
│   └── script.js                 # Row animations and live doctor search
│
├── sql/
│   ├── schema.sql                # Table definitions and constraints
│   ├── triggers.sql               # Trigger and stored function definitions
│   ├── sample_queries.sql          # Joins, subqueries, analytical queries
│   └── seed_data.sql                # Sample dataset (~100+ rows) for testing
│
├── docs/
│   ├── er-diagram.png              # ER diagram (add this)
│   └── screenshots/                 # Application screenshots (add these)
│
├── requirements.txt              # Project dependencies
├── .env.example                   # Sample environment variables
├── .gitignore
├── LICENSE                        # MIT License
└── README.md
```

## ⚙️ Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/abikomberi25/smart-hospital-management.git
cd smart-hospital-management

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up the PostgreSQL database
createdb hospital_db
psql -d hospital_db -f sql/schema.sql
psql -d hospital_db -f sql/triggers.sql
psql -d hospital_db -f sql/seed_data.sql   # optional: sample data to explore the app

# 4. Configure environment variables
cp .env.example .env
# update .env with your local database credentials

# 5. Run the application
python app.py
```

The application will be available at `http://localhost:5000`.

> ⚠️ **Note:** Database credentials should be loaded from environment variables rather than hardcoded in `app.py`. See `.env.example` for the expected configuration before deploying or making the repository public.

## 🔎 Key SQL Implementations

<details>
<summary>Patients with above-average billing (nested subquery)</summary>

```sql
SELECT Patient_ID, Patient_FName
FROM   Patient
WHERE  Patient_ID IN (
    SELECT Patient_ID
    FROM   Bill
    WHERE  Total > (SELECT AVG(Total) FROM Bill)
);
```
</details>

<details>
<summary>Staff distribution by department (LEFT JOIN + GROUP BY)</summary>

```sql
SELECT d.Dept_Name, COUNT(s.Emp_ID)
FROM   Department d
LEFT JOIN Staff s ON d.Dept_ID = s.Dept_ID
GROUP BY d.Dept_Name;
```
</details>

Additional queries are available in [`sql/sample_queries.sql`](sql/sample_queries.sql).

## 🖼️ Screenshots

![Dashboard](docs/screenshots/dashboard.png)
![Patient Profile](docs/screenshots/patient_profile.png)
![Doctors](docs/screenshots/doctors.png)
![Bills](docs/screenshots/bills.png)

## 🚧 Challenges Faced

- Decomposing entities to eliminate transitive dependencies while preserving an intuitive schema
- Sequencing table creation correctly within the foreign key dependency graph
- Designing the Bill → Insurance → Patient relationship chain without introducing circular references
- Implementing PL/pgSQL trigger logic that correctly references row-level values prior to insertion
- Populating 280+ records that remain consistent across all table constraints

## 📚 Learning Outcomes

- Applied normalization theory (1NF → BCNF) to a realistic, multi-entity dataset
- Recognized database design as an iterative process requiring multiple refinement passes
- Used triggers and stored functions to move business logic into the database layer, reducing redundancy in the application code
- Observed how referential integrity constraints surface data quality issues early
- Integrated a Flask front-end with PostgreSQL end-to-end via psycopg2

## 🚀 Roadmap

### ✅ v1.0 — Current Release
- Normalized PostgreSQL schema (1NF → BCNF) with full referential integrity
- Trigger-based billing automation and reusable stored functions
- Flask + Jinja2 interface covering patients, doctors, nurses, appointments, billing, and prescriptions

### 🔜 v2.0 — Planned
- 🔐 **Authentication** — secure login with hashed passwords and session management
- 👤 **Role-based access control** — distinct views and permissions for Admin, Doctor, Nurse, and Receptionist roles
- 🛠️ **Admin panel** — management of staff, departments, and medicine inventory without direct database access
- 📝 **Audit logging** — tracking of record-level changes to bills and prescriptions
- 🔁 **Account management** — password reset and related account flows
- 📈 **Expanded analytics** — occupancy trends, revenue summaries, and department performance metrics
- 🌐 **REST API layer** — to support future mobile or third-party integration

## ✍️ Author

**Abirami P C**

## 📄 License

This project is licensed under the MIT License. See [`LICENSE`](LICENSE) for details.