"""
================================================================================
                    SCHOOL MANAGEMENT SYSTEM
              Class 12 Computer Science / IP Project
================================================================================
"""

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from database import connect_database


def add_student():
    """Register a new student admission."""
    print("\n" + "="*50)
    print("           NEW STUDENT ADMISSION")
    print("="*50)
    
    name = input("Enter Student Full Name: ").strip()
    if not name:
        print("Error: Student name cannot be empty.")
        return

    class_grade = input("Enter Class (e.g. 10, 11, 12): ").strip()
    section = input("Enter Section (e.g. A, B, C): ").strip().upper()
    
    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Error: Roll number must be a valid number.")
        return

    parent_name = input("Enter Father's / Mother's Name: ").strip()
    phone = input("Enter 10-digit Contact Phone Number: ").strip()
    address = input("Enter Residential Address: ").strip()

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        sql = """
        INSERT INTO students (name, class_grade, section, roll_no, parent_name, phone, address, admission_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, CURRENT_DATE)
        """
        cursor.execute(sql, (name, class_grade, section, roll_no, parent_name, phone, address))
        student_id = cursor.lastrowid
        con.commit()

        print("\n" + "*"*50)
        print("  STUDENT REGISTERED SUCCESSFULLY!")
        print(f"  Admission / Student ID : {student_id}")
        print(f"  Name                   : {name}")
        print(f"  Class & Section        : Class {class_grade} - {section}")
        print(f"  Roll Number            : {roll_no}")
        print("*"*50)
    except Exception as err:
        con.rollback()
        print("Failed to register student:", err)
    finally:
        con.close()


def collect_fee():
    """Record a school fee payment for a student."""
    print("\n" + "="*50)
    print("             COLLECT SCHOOL FEE")
    print("="*50)

    try:
        student_id = int(input("Enter Student ID: "))
        amount = float(input("Enter Fee Amount (₹): "))
        if amount <= 0:
            print("Error: Fee amount must be greater than zero.")
            return
    except ValueError:
        print("Error: Invalid numerical input.")
        return

    print("\nFee Quarters:")
    print(" [1] Quarter-1 (Apr-Jun)   [2] Quarter-2 (Jul-Sep)")
    print(" [3] Quarter-3 (Oct-Dec)   [4] Quarter-4 (Jan-Mar)")
    q_choice = input("Select Quarter (1-4): ").strip()
    quarters = {
        "1": "Quarter-1 (Apr-Jun)",
        "2": "Quarter-2 (Jul-Sep)",
        "3": "Quarter-3 (Oct-Dec)",
        "4": "Quarter-4 (Jan-Mar)"
    }
    quarter = quarters.get(q_choice, "Quarter-1 (Apr-Jun)")

    print("\nPayment Modes: [1] Online/NetBanking  [2] UPI  [3] Cheque  [4] Cash")
    m_choice = input("Select Payment Mode (1-4): ").strip()
    modes = {"1": "Online", "2": "UPI", "3": "Cheque", "4": "Cash"}
    payment_mode = modes.get(m_choice, "Online")

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("SELECT name, class_grade, section FROM students WHERE student_id = %s", (student_id,))
        student = cursor.fetchone()

        if not student:
            print(f"Error: Student with ID {student_id} does not exist.")
            return

        name, c_grade, sec = student
        sql = """
        INSERT INTO fees (student_id, quarter, amount, payment_date, payment_mode, payment_status)
        VALUES (%s, %s, %s, CURRENT_DATE, %s, 'Paid')
        """
        cursor.execute(sql, (student_id, quarter, amount, payment_mode))
        fee_id = cursor.lastrowid
        con.commit()

        print("\n" + "-"*50)
        print("FEE RECEIPT GENERATED SUCCESSFULLY!")
        print(f"Receipt / Fee ID : {fee_id}")
        print(f"Student Name     : {name} (Class {c_grade}-{sec})")
        print(f"Fee Quarter      : {quarter}")
        print(f"Amount Paid      : ₹{amount:,.2f}")
        print(f"Payment Mode     : {payment_mode}")
        print(f"Status           : Confirmed (Paid)")
        print("-"*50)
    except Exception as err:
        con.rollback()
        print("Failed to record fee payment:", err)
    finally:
        con.close()


def view_student():
    """Display profile details of a student."""
    print("\n" + "="*50)
    print("             STUDENT PROFILE ENQUIRY")
    print("="*50)

    try:
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("Error: Invalid Student ID.")
        return

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT student_id, name, class_grade, section, roll_no, parent_name, phone, address, admission_date 
            FROM students 
            WHERE student_id = %s
        """, (student_id,))
        row = cursor.fetchone()

        if not row:
            print(f"Error: Student ID #{student_id} not found.")
            return

        print("\n" + "-"*50)
        print(f"Admission ID   : {row[0]}")
        print(f"Student Name   : {row[1]}")
        print(f"Class & Section: Class {row[2]} - Section {row[3]}")
        print(f"Roll Number    : {row[4]}")
        print(f"Parent's Name  : {row[5]}")
        print(f"Contact Phone  : {row[6]}")
        print(f"Address        : {row[7]}")
        print(f"Admission Date : {row[8]}")
        print("-"*50)
    except Exception as err:
        print("Error fetching student profile:", err)
    finally:
        con.close()


def view_fee_history():
    """Display payment history and fee ledger for a student."""
    print("\n" + "="*50)
    print("          STUDENT FEE PAYMENT HISTORY")
    print("="*50)

    try:
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("Error: Invalid Student ID.")
        return

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("SELECT name, class_grade, section FROM students WHERE student_id = %s", (student_id,))
        stu = cursor.fetchone()

        if not stu:
            print(f"Error: Student #{student_id} not found.")
            return

        print(f"\nStudent: {stu[0]} | Class: {stu[1]}-{stu[2]} | Admission ID: #{student_id}")
        print("-" * 80)
        print(f"{'Fee ID':<10}{'Quarter':<25}{'Amount (₹)':<15}{'Date':<15}{'Mode':<12}")
        print("-" * 80)

        cursor.execute("""
            SELECT fee_id, quarter, amount, payment_date, payment_mode 
            FROM fees 
            WHERE student_id = %s 
            ORDER BY payment_date ASC
        """, (student_id,))
        records = cursor.fetchall()

        if not records:
            print("No fee payments recorded yet for this student.")
        else:
            total_paid = 0.0
            for r in records:
                total_paid += float(r[2])
                print(f"{r[0]:<10}{r[1]:<25}{float(r[2]):<15,.2f}{str(r[3]):<15}{r[4]:<12}")
            print("-" * 80)
            print(f"Total Fees Paid: ₹{total_paid:,.2f}")
        print("-" * 80)
    except Exception as err:
        print("Error fetching fee history:", err)
    finally:
        con.close()


def list_all_students():
    """Display table of all registered students."""
    print("\n" + "="*85)
    print("                        STUDENT ADMISSION ENROLLMENT LIST")
    print("="*85)

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT student_id, name, class_grade, section, roll_no, parent_name, phone 
            FROM students 
            ORDER BY class_grade DESC, section, roll_no
        """)
        rows = cursor.fetchall()

        if not rows:
            print("No students enrolled currently.")
            return

        print(f"{'ID':<8}{'Student Name':<22}{'Class-Sec':<12}{'Roll':<8}{'Guardian':<20}{'Phone':<15}")
        print("-" * 85)
        for r in rows:
            print(f"{r[0]:<8}{r[1]:<22}{r[2] + '-' + r[3]:<12}{r[4]:<8}{r[5]:<20}{r[6]:<15}")
        print("-" * 85)
        print(f"Total Enrolled Students: {len(rows)}")
        print("=" * 85)
    except Exception as err:
        print("Error displaying students:", err)
    finally:
        con.close()


def search_student():
    """Search students by name or parent name."""
    print("\n" + "="*50)
    print("             SEARCH STUDENT RECORDS")
    print("="*50)
    query = input("Enter search keyword / name: ").strip()

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT student_id, name, class_grade, section, roll_no, parent_name, phone 
            FROM students 
            WHERE name LIKE %s OR parent_name LIKE %s
        """, (f"%{query}%", f"%{query}%"))
        rows = cursor.fetchall()

        if not rows:
            print(f"No student records found matching '{query}'.")
            return

        print(f"\n{'ID':<8}{'Student Name':<22}{'Class-Sec':<12}{'Roll':<8}{'Guardian':<20}{'Phone':<15}")
        print("-" * 85)
        for r in rows:
            print(f"{r[0]:<8}{r[1]:<22}{r[2] + '-' + r[3]:<12}{r[4]:<8}{r[5]:<20}{r[6]:<15}")
        print("-" * 85)
    except Exception as err:
        print("Search error:", err)
    finally:
        con.close()


def fee_collection_summary():
    """Display revenue and summary of fees collected."""
    print("\n" + "="*60)
    print("               FEES COLLECTION REVENUE SUMMARY")
    print("="*60)

    con = connect_database()
    if not con:
        return

    try:
        cursor = con.cursor()
        cursor.execute("""
            SELECT COUNT(*), SUM(amount), AVG(amount) FROM fees;
        """)
        summary = cursor.fetchone()

        cursor.execute("""
            SELECT payment_mode, COUNT(*), SUM(amount) FROM fees GROUP BY payment_mode;
        """)
        mode_breakdown = cursor.fetchall()

        total_txns = summary[0] if summary[0] else 0
        total_rev = float(summary[1]) if summary[1] else 0.0
        avg_payment = float(summary[2]) if summary[2] else 0.0

        print(f"Total Transactions Processed : {total_txns}")
        print(f"Total School Fees Collected  : ₹{total_rev:,.2f}")
        print(f"Average Receipt Amount       : ₹{avg_payment:,.2f}")
        print("-" * 60)
        print("Payment Mode Breakdown:")
        for mode, count, total in mode_breakdown:
            print(f"  • {mode:<15}: {count} payments | Total: ₹{float(total):,.2f}")
        print("=" * 60)
    except Exception as err:
        print("Error calculating fee summary:", err)
    finally:
        con.close()


def main_menu():
    """Main application loop."""
    while True:
        print("\n" + "="*55)
        print("        DELHI PUBLIC ACADEMY - SCHOOL MANAGEMENT")
        print("              CBSE Class 12 CS / IP Project")
        print("="*55)
        print("  [1] New Student Admission")
        print("  [2] Collect / Record Fee Payment")
        print("  [3] View Student Profile")
        print("  [4] View Student Fee Ledger")
        print("  [5] Display All Enrolled Students")
        print("  [6] Search Student Records")
        print("  [7] Fees Collection Revenue Summary")
        print("  [8] Exit")
        print("="*55)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            collect_fee()
        elif choice == '3':
            view_student()
        elif choice == '4':
            view_fee_history()
        elif choice == '5':
            list_all_students()
        elif choice == '6':
            search_student()
        elif choice == '7':
            fee_collection_summary()
        elif choice == '8':
            print("\nThank you for using School Management System. Goodbye!\n")
            sys.exit(0)
        else:
            print("Invalid choice! Please select an option from 1 to 8.")


if __name__ == "__main__":
    main_menu()
