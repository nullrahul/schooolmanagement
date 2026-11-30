from database import connect_database

con = connect_database()

if con:
    print("Database connected successfully!")
    print("School Management System is ready!")
    con.close()
else:
    print("Failed to connect to database. Please ensure MySQL is running and school_management database is initialized.")
