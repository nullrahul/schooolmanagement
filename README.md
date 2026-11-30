# School Management System - Class 12 CS / IP Project

A complete, CBSE Class 12 compliant Computer Science / Informatics Practices project based on a field study of a senior secondary school (**Delhi Public Academy**). It models student admissions, record keeping, and quarterly fee collections using **Python** and **MySQL**.

---

## 🪟 Quick Start for Windows

### Prerequisites (Install Once)
1. **Python 3.8+** from [python.org](https://www.python.org/downloads/) — check **"Add python.exe to PATH"** during setup.
2. **MySQL Server** running on `localhost:3306`.

### Run in 1 Click
Double-click **`start.bat`**.  
On the first run, it will automatically:
1. Install `mysql-connector-python`
2. Ask for your local MySQL `root` password once (saved locally in `db_config.json`)
3. Create the `school_management` database, tables, and 10 sample students + 15 fee records
4. Launch the interactive menu!

---

## 📁 Directory Structure

```
SchoolManagement/
├── PROJECT_REPORT.md         # Full CBSE Class 12 Project Documentation (Print-Ready)
├── README.md                 # Project guide & instructions
├── school_management.sql     # Complete SQL script (DDL, DML, and 7+ viva queries)
├── database.py               # MySQL connection module
├── setup_db.py               # Automatic database & sample data initializer
├── test_connection.py        # Connection verification test script
├── main.py                   # Interactive menu-driven CLI application
├── requirements.txt          # Python dependencies
└── start.bat                 # Windows 1-click launcher
```

---

## 🚀 Manual Run (macOS / Linux / Terminal)

```bash
# 1. Install dependency (if not already installed)
pip install -r requirements.txt

# 2. Create database & load sample data
python setup_db.py

# 3. Launch application
python main.py
```

### Features Available:
1. **New Student Admission:** Register new student details and assign scholar ID.
2. **Collect / Record Fee Payment:** Generate quarterly fee receipts across UPI, Online, Cheque, and Cash.
3. **View Student Profile:** Look up complete profile by Student ID.
4. **View Student Fee Ledger:** Detailed history of all payments made by a student.
5. **Display All Enrolled Students:** Class-wise sorted roster.
6. **Search Student Records:** Search by student or parent name (`LIKE` query).
7. **Fees Collection Revenue Summary:** Aggregate overview of total fees and payment mode breakdown.
8. **Exit.**
