-- ============================================================
-- Smart Hospital Resource Management System
-- Sample Queries: Joins, Subqueries, and Analytics
-- Database: PostgreSQL 15+
-- ============================================================

-- ------------------------------------------------------------
-- 1. INNER JOIN: Patient appointments with doctor details
-- Returns patients with at least one scheduled appointment,
-- along with the attending doctor's specialization.
-- ------------------------------------------------------------
SELECT p.Patient_FName, p.Patient_LName, d.Specialization, a.Date
FROM   Patient p
JOIN   Appointment a ON p.Patient_ID = a.Patient_ID
JOIN   Doctor d ON a.Doctor_ID = d.Doctor_ID;

-- ------------------------------------------------------------
-- 2. LEFT JOIN: Patients and insurance coverage
-- Patients without insurance appear with NULL insurance fields.
-- ------------------------------------------------------------
SELECT p.Patient_FName, i.Provider, i.Plan
FROM   Patient p
LEFT JOIN Insurance i ON p.Patient_ID = i.Patient_ID;

-- ------------------------------------------------------------
-- 3. RIGHT JOIN: Departments and staff members
-- Includes staff whose department assignment may be pending.
-- ------------------------------------------------------------
SELECT d.Dept_Name, s.Emp_FName
FROM   Department d
RIGHT JOIN Staff s ON d.Dept_ID = s.Dept_ID;

-- ------------------------------------------------------------
-- 4. Multiple JOIN: Prescriptions with patient and medicine details
-- ------------------------------------------------------------
SELECT p.Patient_FName, m.M_Name, pr.Dosage
FROM   Prescription pr
JOIN   Patient p ON pr.Patient_ID = p.Patient_ID
JOIN   Medicine m ON pr.Medicine_ID = m.Medicine_ID;

-- ------------------------------------------------------------
-- 5. Aggregate query: Staff count per department
-- ------------------------------------------------------------
SELECT Dept_ID, COUNT(*) AS Total_Staff
FROM   Staff
GROUP BY Dept_ID;

-- ------------------------------------------------------------
-- 6. Nested subquery: Patients with above-average total bills
-- ------------------------------------------------------------
SELECT Patient_FName, Patient_LName
FROM   Patient
WHERE  Patient_ID IN (
    SELECT Patient_ID
    FROM   Bill
    WHERE  Total > (SELECT AVG(Total) FROM Bill)
);

-- ------------------------------------------------------------
-- 7. Index usage example
-- Improves performance for name-based patient lookups.
-- (Index is created once in schema.sql — shown here for reference.)
-- ------------------------------------------------------------
-- CREATE INDEX idx_patient_name ON Patient (Patient_FName);

SELECT * FROM Patient WHERE Patient_FName = 'Aarav';

-- ------------------------------------------------------------
-- 8 & 9. Trigger and stored functions
-- See triggers.sql for the full PostgreSQL implementations of:
--   - update_balance (trigger)
--   - get_patient_bills(pid)
--   - get_total_salary(eid)
-- ------------------------------------------------------------