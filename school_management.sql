-- =======================================================
-- SCHOOL MANAGEMENT SYSTEM
-- Class 12 Computer Science / Informatics Practices Project
-- Database: school_management
-- =======================================================

-- 1. CREATE DATABASE
CREATE DATABASE IF NOT EXISTS school_management;
USE school_management;

-- 2. CREATE TABLES
CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    class_grade VARCHAR(10) NOT NULL,
    section VARCHAR(5) NOT NULL,
    roll_no INT NOT NULL,
    parent_name VARCHAR(100),
    phone VARCHAR(15),
    address VARCHAR(255),
    admission_date DATE DEFAULT (CURRENT_DATE)
);

CREATE TABLE IF NOT EXISTS fees (
    fee_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    quarter VARCHAR(20) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    payment_date DATE DEFAULT (CURRENT_DATE),
    payment_mode VARCHAR(20) DEFAULT 'Online',
    payment_status VARCHAR(20) DEFAULT 'Paid',
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- 3. INSERT SAMPLE STUDENTS
INSERT INTO students (student_id, name, class_grade, section, roll_no, parent_name, phone, address, admission_date) VALUES
(501, 'Aarav Sharma', '12', 'A', 1, 'Ramesh Sharma', '9876543210', '12 Rajouri Garden, New Delhi', '2025-04-10'),
(502, 'Priya Patel', '12', 'A', 2, 'Sanjay Patel', '9811223344', '45 MG Road, New Delhi', '2025-04-10'),
(503, 'Rohan Verma', '12', 'B', 1, 'Sunil Verma', '9922334455', '78 Civil Lines, New Delhi', '2025-04-11'),
(504, 'Ananya Iyer', '11', 'A', 1, 'Subramanian Iyer', '9733445566', '23 Anna Nagar, New Delhi', '2025-04-12'),
(505, 'Vikram Singh', '11', 'A', 2, 'Rajender Singh', '9644556677', '56 Janakpuri, New Delhi', '2025-04-12'),
(506, 'Sneha Kulkarni', '12', 'B', 2, 'Vinod Kulkarni', '9555667788', '89 Rohini Sector 9, New Delhi', '2025-04-13'),
(507, 'Mohit Gupta', '10', 'A', 1, 'Dinesh Gupta', '9466778899', '14 Model Town, New Delhi', '2025-04-14'),
(508, 'Kavita Nair', '10', 'A', 2, 'Unnikrishnan Nair', '9377889900', '67 Vasant Kunj, New Delhi', '2025-04-14'),
(509, 'Rahul Mehra', '12', 'A', 3, 'Vijay Mehra', '9288990011', '90 Saket, New Delhi', '2025-04-15'),
(510, 'Divya Joshi', '11', 'B', 1, 'Mahesh Joshi', '9199001122', '34 Dwarka Sector 6, New Delhi', '2025-04-15')
ON DUPLICATE KEY UPDATE name=VALUES(name);

-- 4. INSERT SAMPLE FEE RECORDS
INSERT INTO fees (student_id, quarter, amount, payment_date, payment_mode, payment_status) VALUES
(501, 'Quarter-1 (Apr-Jun)', 15000.00, '2026-04-05', 'Online', 'Paid'),
(501, 'Quarter-2 (Jul-Sep)', 15000.00, '2026-07-08', 'UPI', 'Paid'),
(501, 'Quarter-3 (Oct-Dec)', 15000.00, '2026-10-04', 'NetBanking', 'Paid'),
(502, 'Quarter-1 (Apr-Jun)', 15000.00, '2026-04-06', 'Cheque', 'Paid'),
(502, 'Quarter-2 (Jul-Sep)', 15000.00, '2026-07-10', 'Online', 'Paid'),
(503, 'Quarter-1 (Apr-Jun)', 15000.00, '2026-04-08', 'Cash', 'Paid'),
(504, 'Quarter-1 (Apr-Jun)', 14000.00, '2026-04-05', 'UPI', 'Paid'),
(504, 'Quarter-2 (Jul-Sep)', 14000.00, '2026-07-06', 'Online', 'Paid'),
(505, 'Quarter-1 (Apr-Jun)', 14000.00, '2026-04-09', 'Cash', 'Paid'),
(506, 'Quarter-1 (Apr-Jun)', 15000.00, '2026-04-11', 'Online', 'Paid'),
(506, 'Quarter-2 (Jul-Sep)', 15000.00, '2026-07-15', 'UPI', 'Paid'),
(507, 'Quarter-1 (Apr-Jun)', 13000.00, '2026-04-12', 'Cheque', 'Paid'),
(508, 'Quarter-1 (Apr-Jun)', 13000.00, '2026-04-10', 'Online', 'Paid'),
(508, 'Quarter-2 (Jul-Sep)', 13000.00, '2026-07-12', 'UPI', 'Paid'),
(509, 'Quarter-1 (Apr-Jun)', 15000.00, '2026-04-07', 'Online', 'Paid');

-- =======================================================
-- 5. IMPORTANT CLASS 12 SQL QUERIES (For Practical & Viva)
-- =======================================================

-- Query 1: List all student details ordered by Class and Roll Number
SELECT student_id, name, class_grade, section, roll_no, phone 
FROM students 
ORDER BY class_grade DESC, section, roll_no;

-- Query 2: Display count of students in each class
SELECT class_grade, COUNT(*) AS student_count 
FROM students 
GROUP BY class_grade;

-- Query 3: Calculate total school fee revenue collected to date
SELECT COUNT(*) AS total_transactions, SUM(amount) AS total_fee_collected, AVG(amount) AS average_fee_payment 
FROM fees;

-- Query 4: Join students and fees to generate fee receipt details for student 501
SELECT s.student_id, s.name, s.class_grade, s.section, f.fee_id, f.quarter, f.amount, f.payment_date, f.payment_mode
FROM students s
JOIN fees f ON s.student_id = f.student_id
WHERE s.student_id = 501
ORDER BY f.payment_date DESC;

-- Query 5: Find students in Class 12 Section A
SELECT student_id, name, roll_no, parent_name, phone 
FROM students 
WHERE class_grade = '12' AND section = 'A';

-- Query 6: Group fee collection by payment mode (UPI, Cash, Online, Cheque)
SELECT payment_mode, COUNT(*) AS transactions_count, SUM(amount) AS total_amount
FROM fees 
GROUP BY payment_mode;

-- Query 7: Search students by name pattern
SELECT student_id, name, class_grade, section, parent_name, phone 
FROM students 
WHERE name LIKE 'A%' OR name LIKE 'R%';
