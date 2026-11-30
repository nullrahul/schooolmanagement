# AISSCE COMPUTER SCIENCE / INFORMATICS PRACTICES PROJECT REPORT
## ACADEMIC YEAR 2026-2027

---

# **SCHOOL MANAGEMENT SYSTEM**
### *A Field Study and Relational Database Implementation for Educational Administration*

---

**Submitted by:**  
- **Student Name:** [Student Name]  
- **Class / Section:** XII - A  
- **Roll Number:** [CBSE Roll Number]  
- **Subject:** Computer Science (083) / Informatics Practices (065)  
- **School:** [School Name], New Delhi  

**Under the Guidance of:**  
- **Teacher In-Charge / Guide:** [Teacher's Name]  
- **Department of Computer Science**  

---

\pagebreak

## **CERTIFICATE**

This is to certify that **[Student Name]**, a student of Class **XII**, has successfully completed the project work entitled **"SCHOOL MANAGEMENT SYSTEM"** under the guidance and supervision of **[Teacher's Name]** during the academic year 2026–2027 in partial fulfillment of the practical examination conducted by the **Central Board of Secondary Education (CBSE)**.

The project incorporates field visit analysis of a local senior secondary school, database design, SQL querying, and Python database connectivity as per the prescribed senior secondary curriculum.

<br><br>
_________________________ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; _________________________  
**Internal Examiner** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **External Examiner**  

<br>
_________________________  
**Principal's Signature & Seal**  

---

\pagebreak

## **ACKNOWLEDGEMENT**

I would like to express my sincere gratitude to our respected Principal, **[Principal Name]**, and my Computer Science / Informatics Practices teacher, **[Teacher's Name]**, for their invaluable guidance, constant encouragement, and constructive feedback throughout the course of this project.

I also extend my heartfelt appreciation to the Vice Principal, **Mrs. Sunita Mehra**, and the Administrative & Accounts Officer at **Delhi Public Academy (Senior Secondary School)** for granting permission for the field study, explaining the annual student admission lifecycle, fee management procedures, CBSE UDISE+ compliance, and operational administrative challenges.

Finally, I thank my parents and peers for their continuous support in completing this project.

<br>
**[Student Name]**  
Class XII  

---

\pagebreak

## **TABLE OF CONTENTS**

1. **Introduction & Objective**
2. **Field Visit Report & Case Study**
   - 2.1 Profile & Brief History of the School
   - 2.2 Day-to-Day Functioning of School Administration
   - 2.3 How Educational Data is Generated, Stored & Managed
   - 2.4 Data Maintenance: Online vs Offline Workflow Analysis
   - 2.5 Practical Problems & Operational Challenges Faced by School Staff
3. **System Requirements & Environment**
4. **Database Design & Architecture**
   - 4.1 Entity-Relationship (ER) Overview
   - 4.2 Data Dictionary (Table Schemas)
5. **SQL Implementation**
   - 5.1 DDL Commands (Data Definition)
   - 5.2 DML Commands (Data Manipulation & Sample Data)
   - 5.3 Essential SQL Queries (CBSE Practical & Viva Questions)
6. **Python Application Source Code**
   - 6.1 Database Connector (`database.py`)
   - 6.2 Connection Tester (`test_connection.py`)
   - 6.3 Interactive Menu-Driven System (`main.py`)
7. **Testing & Sample Run Outputs**
8. **Conclusion & Future Scope**
9. **Bibliography**

---

\pagebreak

## **1. INTRODUCTION & OBJECTIVE**

Educational institutions manage vast volumes of records, ranging from new student admissions, attendance registers, and academic progress reports to quarterly fee collection and certification. Efficient record keeping ensures transparency, regulatory compliance, and seamless communication between school authorities and parents.

### **Objectives of the Project:**
1. **Field Investigation:** To visit a recognized local senior secondary school, observe its administrative workflows, and investigate how student profiles, academic batches, and fee records are maintained.
2. **Database Design:** To develop a normalized relational schema (`students` and `fees` tables) enforcing referential integrity (`FOREIGN KEY ... ON DELETE CASCADE`).
3. **SQL Querying:** To execute essential DDL, DML, and DQL operations including multi-column sorting, grouping by grade and payment modes, summary aggregations, and table joins.
4. **Software Development:** To build an interactive, menu-driven Python application using `mysql-connector-python` facilitating student admissions, fee collections, ledger enquiries, and search capabilities for school administrative staff.

---

\pagebreak

## **2. FIELD VISIT REPORT & CASE STUDY**

* **Organization Visited:** Delhi Public Academy / Local Senior Secondary School  
* **Date of Visit:** 18th November 2026  
* **Key Officials Interviewed:** Vice Principal (Mrs. Sunita Mehra) & Chief Accounts Officer  

### **2.1 Profile & Brief History of the Organization**
Founded in 1988, the institution has grown from a modest primary setup into a premier CBSE-affiliated Senior Secondary School educating over 2,500 students from Nursery through Grade XII across Science, Commerce, and Humanities streams. The institution features modern science laboratories, smart classrooms, sports complexes, and computer labs.

### **2.2 Day-to-Day Functioning of School Administration**
The administrative machinery operates across three primary departments:
1. **Admissions & Student Welfare Desk:**
   - Manages annual admission announcements, registrations, verification of birth certificates and transfer certificates (TC), and generates unique Student IDs (Scholar Numbers).
2. **Accounts & Fee Collection Department:**
   - Issues quarterly fee bills, manages online payment gateways, reconciles bank settlements with student ledgers, and follows up on fee defaulters.
3. **Academic & Examination Cell:**
   - Schedules periodic evaluations, internal assessments, and maintains cumulative record cards for CBSE LOC (List of Candidates) registration.

---

### **2.3 How Educational Data is Generated, Stored & Managed**

#### **A. Data Generation:**
* **Admission Forms:** Data enters the system during enrollment (Student Name, DOB, Parent Names, Address, Phone, Category, Previous School).
* **Fee Collection Events:** Quarterly payments initiated via Net Banking, UPI, cheques, or cash counters generate timestamped fee receipts.
* **Attendance & Assessment:** Daily attendance logged by class teachers and exam marks entered by subject faculties.

#### **B. Data Storage:**
* **Database Architecture:** A centralized Relational Database Management System (MySQL) hosting student profiles and transaction ledgers.
* **National Portals Synchronization:** Key fields (Aadhaar, PEN number, category) are synchronized with the Central Ministry of Education's **UDISE+** (Unified District Information System for Education) and CBSE's **OASIS** portal.

#### **C. Data Management & Integrity:**
* **Unique Identification:** Each student is assigned a permanent `student_id` which acts as the foreign key in fee transactions, report cards, and library cards.
* **Cascade Constraints:** In the event of record deprecation or deletion, related transactional records are managed safely to avoid orphan data.

---

### **2.4 Data Maintenance: Online vs Offline Workflow Analysis**

| Parameter | Online Data Maintenance | Offline Data Maintenance |
| :--- | :--- | :--- |
| **System** | School ERP Web Portal & Mobile App. | Hardcopy Class Registers, Office Ledger Books, Vault Archives. |
| **Data Types** | Student profile, online fee receipts, digital attendance, exam marks. | Original Transfer Certificates (TC), birth certificate copies, physical admission forms. |
| **Accessibility** | 24x7 web access for parents, teachers, and school management. | Physical inspection inside administrative record room during school hours. |
| **Backup Strategy** | Automated daily cloud/server MySQL database dumps. | Locked fire-resistant cabinets, physical voucher files. |
| **Primary Advantage**| Instant search, paperless fee collections, automated SMS alerts. | Immune to server downtime, legal evidentiary permanence for date of birth disputes. |

---

### **2.5 Practical Problems & Operational Challenges Faced by School Staff**

1. **Fee Reconciliation Bottlenecks:**
   - When parents pay fees through multiple offline and online modes (UPI, direct NEFT to school bank account, cheque), linking unidentified bank credits to specific student roll numbers causes reconciliation delays.
2. **Server Glitches During Admission & Board Registration Deadlines:**
   - Heavy network traffic during CBSE LOC submissions or annual admission windows leads to server timeouts and duplicate submission attempts.
3. **Inaccurate Contact Information:**
   - Parents frequently change mobile numbers or residences without updating the school office, resulting in failed emergency notifications and fee reminders.
4. **Physical Document Deterioration:**
   - Maintaining paper admission files over decades poses risks from moisture, pest damage, and misplacement in physical record rooms.

---

\pagebreak

## **3. SYSTEM REQUIREMENTS & ENVIRONMENT**

### **Hardware Requirements:**
* **Processor:** Dual Core 2.0 GHz or higher (Intel/AMD/Apple Silicon)
* **RAM:** 4 GB RAM minimum
* **Storage:** 500 MB free hard disk space
* **Input/Output:** Standard Keyboard, Mouse, and Monitor (1024x768 resolution)

### **Software Requirements:**
* **Operating System:** Windows 10/11, macOS, or Linux
* **Programming Environment:** Python 3.8+
* **Database Management System:** MySQL Server 8.0+
* **Python Connector:** `mysql-connector-python`

---

\pagebreak

## **4. DATABASE DESIGN & ARCHITECTURE**

### **4.1 Entity-Relationship (ER) Overview**
* **Relationship:** One-to-Many (`1 : M`)
* One student can make multiple fee payments across academic quarters.
* `student_id` is the **PRIMARY KEY** in `students` and the **FOREIGN KEY** in `fees`.

```
+------------------------------------+             +------------------------------------+
|              STUDENTS              |             |                FEES                |
+------------------------------------+             +------------------------------------+
| student_id   (INT, PK, AUTO_INC)   | 1         M | fee_id         (INT, PK, AUTO_INC) |
| name         (VARCHAR(100), NOT NULL)------------<| student_id     (INT, FK)           |
| class_grade  (VARCHAR(10), NOT NULL)|             | quarter        (VARCHAR(20))       |
| section      (VARCHAR(5), NOT NULL)|             | amount         (DECIMAL(10,2))     |
| roll_no      (INT, NOT NULL)       |             | payment_date   (DATE)              |
| parent_name  (VARCHAR(100))        |             | payment_mode   (VARCHAR(20))       |
| phone        (VARCHAR(15))         |             | payment_status (VARCHAR(20))       |
| address      (VARCHAR(255))        |             +------------------------------------+
| admission_date(DATE)               |
+------------------------------------+
```

### **4.2 Data Dictionary (Table Schemas)**

#### **Table 1: `students`**
| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `student_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique Admission / Scholar Number |
| `name` | VARCHAR(100) | NOT NULL | Full name of the student |
| `class_grade` | VARCHAR(10) | NOT NULL | Class / Standard (e.g., '10', '11', '12') |
| `section` | VARCHAR(5) | NOT NULL | Section (e.g., 'A', 'B') |
| `roll_no` | INT | NOT NULL | Class roll number |
| `parent_name` | VARCHAR(100) | None | Father's or Mother's name |
| `phone` | VARCHAR(15) | None | 10-digit primary contact number |
| `address` | VARCHAR(255) | None | Residential address |
| `admission_date`| DATE | DEFAULT CURRENT_DATE | Date of formal admission into school |

#### **Table 2: `fees`**
| Column Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `fee_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique fee receipt identifier |
| `student_id` | INT | FOREIGN KEY, NOT NULL | References `students(student_id)` |
| `quarter` | VARCHAR(20) | NOT NULL | Academic quarter (e.g. 'Quarter-1 (Apr-Jun)') |
| `amount` | DECIMAL(10,2) | NOT NULL | Amount paid in Indian Rupees (₹) |
| `payment_date`| DATE | DEFAULT CURRENT_DATE | Date on which payment was cleared |
| `payment_mode`| VARCHAR(20) | DEFAULT 'Online' | Method: 'Online', 'UPI', 'Cheque', 'Cash' |
| `payment_status`| VARCHAR(20)| DEFAULT 'Paid' | Transaction status |

---

\pagebreak

## **5. SQL IMPLEMENTATION**

### **5.1 DDL Script**
```sql
CREATE DATABASE IF NOT EXISTS school_management;
USE school_management;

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
```

### **5.2 DML Script - Sample Data**
```sql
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
(510, 'Divya Joshi', '11', 'B', 1, 'Mahesh Joshi', '9199001122', '34 Dwarka Sector 6, New Delhi', '2025-04-15');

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
```

---

### **5.3 Essential SQL Queries (Practical Examination & Viva)**

#### **Query 1: List student records ordered by Class and Roll Number**
```sql
SELECT student_id, name, class_grade, section, roll_no, phone 
FROM students 
ORDER BY class_grade DESC, section, roll_no;
```

#### **Query 2: Group and count students by Class**
```sql
SELECT class_grade, COUNT(*) AS student_count 
FROM students 
GROUP BY class_grade;
```

#### **Query 3: Calculate total school fee revenue and average fee transaction amount**
```sql
SELECT 
    COUNT(*) AS total_transactions, 
    SUM(amount) AS total_fee_collected, 
    AVG(amount) AS average_fee_payment 
FROM fees;
```

#### **Query 4: Join `students` and `fees` to retrieve complete payment history for Student #501**
```sql
SELECT 
    s.student_id, 
    s.name, 
    s.class_grade, 
    s.section, 
    f.fee_id, 
    f.quarter, 
    f.amount, 
    f.payment_date, 
    f.payment_mode
FROM students s
JOIN fees f ON s.student_id = f.student_id
WHERE s.student_id = 501
ORDER BY f.payment_date DESC;
```

#### **Query 5: Find fee collection categorized by payment mode**
```sql
SELECT payment_mode, COUNT(*) AS transactions_count, SUM(amount) AS total_amount
FROM fees 
GROUP BY payment_mode;
```

---

\pagebreak

## **6. PYTHON SOURCE CODE**
*(Refer to `database.py`, `test_connection.py`, and `main.py` in the project directory for full implementation)*

---

\pagebreak

## **7. TESTING & SAMPLE RUN OUTPUTS**

### **7.1 All Registered Students Listing (Menu Option 5)**
```
=====================================================================================
                        STUDENT ADMISSION ENROLLMENT LIST
=====================================================================================
ID      Student Name          Class-Sec   Roll    Guardian            Phone          
-------------------------------------------------------------------------------------
501     Aarav Sharma          12-A        1       Ramesh Sharma       9876543210     
502     Priya Patel           12-A        2       Sanjay Patel        9811223344     
509     Rahul Mehra           12-A        3       Vijay Mehra         9288990011     
503     Rohan Verma           12-B        1       Sunil Verma         9922334455     
506     Sneha Kulkarni        12-B        2       Vinod Kulkarni      9555667788     
504     Ananya Iyer           11-A        1       Subramanian Iyer    9733445566     
505     Vikram Singh          11-A        2       Rajender Singh      9644556677     
510     Divya Joshi           11-B        1       Mahesh Joshi        9199001122     
507     Mohit Gupta           10-A        1       Dinesh Gupta        9466778899     
508     Kavita Nair           10-A        2       Unnikrishnan Nair   9377889900     
-------------------------------------------------------------------------------------
Total Enrolled Students: 10
=====================================================================================
```

### **7.2 Total Fee Collection Revenue Summary (Menu Option 7)**
```
============================================================
               FEES COLLECTION REVENUE SUMMARY
============================================================
Total Transactions Processed : 15
Total School Fees Collected  : ₹216,000.00
Average Receipt Amount       : ₹14,400.00
------------------------------------------------------------
Payment Mode Breakdown:
  • Online         : 6 payments | Total: ₹87,000.00
  • UPI            : 4 payments | Total: ₹57,000.00
  • NetBanking     : 1 payments | Total: ₹15,000.00
  • Cheque         : 2 payments | Total: ₹28,000.00
  • Cash           : 2 payments | Total: ₹29,000.00
============================================================
```

---

\pagebreak

## **8. CONCLUSION & FUTURE SCOPE**

### **Conclusion:**
The School Management System effectively automates the essential administrative responsibilities of a senior secondary school. By combining a real-world field study with relational database modeling in MySQL and Python, the project proves how digital data storage reduces administrative friction and streamlines fee management.

### **Future Scope:**
1. Integration of an automated SMS/WhatsApp API for notifying parents when fees are due.
2. Development of a graphical dashboard displaying class-wise student attendance charts.
3. Addition of an examination report-card generation module computing percentage and CBSE grades.

---

\pagebreak

## **9. BIBLIOGRAPHY**

1. **NCERT Textbook:** *Computer Science with Python for Class XII*, NCERT.
2. **Preeti Arora & Sumita Arora:** *Informatics Practices & Computer Science - Class 12*, Dhanpat Rai & Co.
3. **Ministry of Education, Govt. of India:** *UDISE+ Guidelines for School Records*.
4. **MySQL Documentation:** *MySQL 8.0 Reference Manual*, Oracle.
5. **Python Software Foundation:** *mysql-connector-python Official Docs*.
