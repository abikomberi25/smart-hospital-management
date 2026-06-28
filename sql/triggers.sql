-- ============================================================
-- Smart Hospital Resource Management System
-- Trigger and Stored Function Definitions
-- Database: PostgreSQL 15+
--
-- NOTE: PostgreSQL does not support MySQL's
-- "DELIMITER" / "SET NEW.col = ..." trigger syntax, or MySQL-style
-- CREATE PROCEDURE / RETURNS ... DETERMINISTIC functions.
-- The logic below is preserved exactly but expressed in
-- valid PL/pgSQL.
-- ============================================================

-- ------------------------------------------------------------
-- Trigger: Auto-update Remaining Balance on Bill insert
-- Fires BEFORE INSERT and deducts a fixed insurance deductible
-- of 1000 from the bill Total to compute Remaining_Balance.
-- ------------------------------------------------------------
CREATE OR REPLACE FUNCTION update_balance_func()
RETURNS TRIGGER AS $$
BEGIN
    NEW.Remaining_Balance := NEW.Total - 1000;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_balance
BEFORE INSERT ON Bill
FOR EACH ROW
EXECUTE FUNCTION update_balance_func();

-- ------------------------------------------------------------
-- Function: Retrieve all bills for a given patient
-- (equivalent to the original GetPatientBills procedure)
-- ------------------------------------------------------------
CREATE OR REPLACE FUNCTION get_patient_bills(pid INT)
RETURNS TABLE (
    bill_id            INT,
    bill_date          DATE,
    room_cost          DECIMAL(10,2),
    test_cost          DECIMAL(10,2),
    other_charges      DECIMAL(10,2),
    m_cost             DECIMAL(10,2),
    total              DECIMAL(10,2),
    patient_id         INT,
    remaining_balance  DECIMAL(10,2),
    policy_number      VARCHAR(20)
)
AS $$
BEGIN
    RETURN QUERY
    SELECT b.Bill_ID, b.Date, b.Room_Cost, b.Test_Cost, b.Other_Charges,
           b.M_Cost, b.Total, b.Patient_ID, b.Remaining_Balance, b.Policy_Number
    FROM   Bill b
    WHERE  b.Patient_ID = pid;
END;
$$ LANGUAGE plpgsql;

-- Usage:
-- SELECT * FROM get_patient_bills(1);

-- ------------------------------------------------------------
-- Function: Calculate total compensation (salary + bonus)
-- for a given employee
-- (equivalent to the original GetTotalSalary function)
-- ------------------------------------------------------------
CREATE OR REPLACE FUNCTION get_total_salary(eid INT)
RETURNS DECIMAL(10,2) AS $$
DECLARE
    total DECIMAL(10,2);
BEGIN
    SELECT Salary + COALESCE(Bonus, 0)
    INTO   total
    FROM   Payroll
    WHERE  Emp_ID = eid;

    RETURN total;
END;
$$ LANGUAGE plpgsql;

-- Usage:
-- SELECT get_total_salary(101);