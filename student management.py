import mysql.connector as con
from prettytable import PrettyTable
def connect_to_db():
    return con.connect(host="localhost", user="root", password="root1234", database="STUDENT_MANAGEMENT_SYSTEM")
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234")

cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS STUDENT_MANAGEMENT_SYSTEM;")
cursor.execute("USE STUDENT_MANAGEMENT_SYSTEM;")


cursor.execute('''
CREATE TABLE IF NOT EXISTS STUDENT_DETAILS (
    ADMISSION_NUMBER INT PRIMARY KEY,
    NAME VARCHAR(100),
    GENDER VARCHAR(2),
    PHONE_NUMBER VARCHAR(10), 
    EMAIL VARCHAR(100),
    STREAM VARCHAR(50),
    MARKS INT
);
''')


cursor.execute('''
CREATE TABLE IF NOT EXISTS GRADES (
    ADMISSION_NUMBER INT,
    SUBJECT VARCHAR(50),
    TERM_1_EXAM FLOAT,
    TERM_2_EXAM FLOAT,
    FINAL_TERM FLOAT,
    TOTAL_AVG FLOAT,
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
); 
''')



cursor.execute('''
CREATE TABLE IF NOT EXISTS HEALTH (
    ADMISSION_NUMBER INT,
    HEIGHT FLOAT,
    WEIGHT FLOAT,
    BLOOD_TYPE VARCHAR(5),
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
);
''')


cursor.execute('''
CREATE TABLE IF NOT EXISTS FEE_DETAILS (
    ADMISSION_NUMBER INT,
    TOTAL_FEE FLOAT,
    PAID_AMOUNT FLOAT,
    DUE_DATE DATE,
    FOREIGN KEY (ADMISSION_NUMBER) REFERENCES STUDENT_DETAILS(ADMISSION_NUMBER)
);
''')


#---------------------------------------------------------------

#cursor.execute(
'''
INSERT INTO STUDENT_DETAILS values
    (4521, 'John Doe', 'M', '876543210', 'johndoe@example.com', 'Science', 510),
    (9832, 'Emma Watson', 'F', '123456789', 'emmawatson@example.com', 'Commerce', 552),
    (5723, 'Liam Smith', 'M', '234567890', 'liamsmith@example.com', 'Humanities', 468),
    (2308, 'Sophia Turner', 'F', '345678901', 'sophiaturner@example.com', 'Science', 528),
    (6901, 'Noah Johnson', 'M', '456789012', 'noahjohnson@example.com', 'Science', 495),
    (3145, 'Ava Brown', 'F', '567890123', 'avabrown@example.com', 'Commerce', 540),
    (8276, 'Mia Davis', 'F', '678901234', 'miadavis@example.com', 'Humanities', 475),
    (5093, 'William Lee', 'M', '789012345', 'williamlee@example.com', 'Science', 515),
    (6781, 'Isabella Wilson', 'F', '890123456', 'isabellawilson@example.com', 'Commerce', 560),
    (3924, 'James Taylor', 'M', '901234567', 'jamestaylor@example.com', 'Humanities', 430)
'''
#cursor.execute(
'''
INSERT INTO GRADES values
    (4521, 'Physics', 85.5, 78.0, 90.0, 84.5),
    (4521, 'Chemistry', 88.0, 80.5, 91.0, 86.5),
    (4521, 'Mathematics', 90.0, 82.5, 94.0, 88.8),
    (9832, 'Economics', 72.0, 78.5, 85.0, 78.5),
    (9832, 'Accountancy', 75.5, 80.0, 86.5, 80.7),
    (9832, 'Business Studies', 78.0, 82.5, 88.0, 82.8),
    (5723, 'History', 70.0, 65.0, 72.0, 69.0),
    (5723, 'Geography', 73.5, 68.0, 75.0, 72.2),
    (5723, 'Political Science', 75.0, 72.0, 78.0, 75.0),
    (2308, 'Physics', 85.0, 88.0, 91.0, 88.0),
    (2308, 'Chemistry', 87.0, 85.0, 89.0, 87.0),
    (2308, 'Mathematics', 89.5, 86.0, 92.5, 89.3),
    (6901, 'Physics', 80.0, 75.5, 80.0, 78.5),
    (6901, 'Chemistry', 82.0, 77.0, 84.0, 81.0),
    (6901, 'Mathematics', 85.0, 80.0, 88.0, 84.3),
    (3145, 'Economics', 80.0, 76.5, 83.0, 79.8),
    (3145, 'Accountancy', 83.5, 78.0, 86.0, 82.5),
    (3145, 'Business Studies', 85.0, 79.0, 87.5, 83.8),
    (8276, 'History', 68.0, 72.5, 70.0, 70.2),
    (8276, 'Geography', 71.0, 74.0, 75.5, 73.5),
    (8276, 'Political Science', 73.5, 75.0, 78.0, 75.5),
    (5093, 'Physics', 90.0, 85.0, 93.5, 89.5),
    (5093, 'Chemistry', 92.0, 87.5, 95.0, 91.5),
    (5093, 'Mathematics', 94.0, 88.0, 96.0, 92.7),
    (6781, 'Economics', 76.0, 80.5, 84.0, 80.2),
    (6781, 'Accountancy', 78.0, 82.0, 85.0, 81.0),
    (6781, 'Business Studies', 80.0, 83.5, 87.0, 83.5),
    (3924, 'History', 65.0, 70.0, 68.0, 67.6),
    (3924, 'Geography', 67.5, 71.0, 69.5, 69.3),
    (3924, 'Political Science', 69.0, 72.0, 70.0, 70.7)
'''
#cursor.execute(
'''
INSERT INTO HEALTH values
    (4521, 5.9, 70.5, 'O+'),
    (9832, 5.5, 58.0, 'A+'),
    (5723, 5.7, 65.0, 'B+'),
    (2308, 5.8, 62.5, 'AB+'),
    (6901, 6.0, 74.0, 'O-'),
    (3145, 5.6, 59.5, 'A-'),
    (8276, 5.4, 54.5, 'B-'),
    (5093, 6.1, 80.0, 'O+'),
    (6781, 5.8, 68.0, 'AB-'),
    (3924, 5.7, 63.0, 'A+')
'''
#cursor.execute(
'''
INSERT INTO FEE_DETAILS VALUES


    (4521, 50000, 50000, None),
    (9832, 45000, 40000, '2024-12-01'),
    (5723, 40000, 40000, None),
    (2308, 48000, 46000, '2024-11-30'),
    (6901, 50000, 50000, None),
    (3145, 45000, 44000, '2024-11-28'),
    (8276, 40000, 40000, None),
    (5093, 52000, 50000, '2024-12-05'),
    (6781, 46000, 46000, None),
    (3924, 42000, 41000, '2024-11-25')
'''


connection.commit()
connection.close()

def search_student():
    print("***************** STUDENT DETAILS ***********************")
    name = input("Enter name to search student Name: ")
    
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM STUDENT_DETAILS WHERE NAME LIKE '%{}%'".format(name))
    results = cursor.fetchall()
    print(results)
    
    if results:
        table = PrettyTable()
        table.field_names = ["ADMISSION_NUMBER", "NAME", "GENDER", "PHONE_NUMBER", "EMAIL", "STREAM", "MARKS"]
        
        for row in results:
            table.add_row(row)
        
    print(table)
    db.close()

def update_details():
    db = connect_to_db()
    cursor = db.cursor()
    print('''1. Update Name
2. Update Gender
3. Update Phone Number
4. Update Email
5. Update Stream''')
    option = int(input("Enter your choice to update: "))
    admission_number = input("Enter Admission Number to update data for: ")

    if option == 1:
        new_value = input("Enter the updated name: ")
        cursor.execute("UPDATE STUDENT_DETAILS SET NAME = %s WHERE ADMISSION_NUMBER = %s", (new_value, admission_number))
    elif option == 2:
        new_value = input("Enter the updated gender (M/F): ")
        cursor.execute("UPDATE STUDENT_DETAILS SET GENDER = %s WHERE ADMISSION_NUMBER = %s", (new_value, admission_number))
    elif option == 3:
        new_value = input("Enter the updated phone number (10 digits): ")
        if len(new_value) == 10 and new_value.isdigit():
            cursor.execute("UPDATE STUDENT_DETAILS SET PHONE_NUMBER = %s WHERE ADMISSION_NUMBER = %s", (new_value, admission_number))
        else:
            print("Invalid phone number. Update aborted.")
            db.close()
            return
    elif option == 4:
        new_value = input("Enter the updated email: ")
        cursor.execute("UPDATE STUDENT_DETAILS SET EMAIL = %s WHERE ADMISSION_NUMBER = %s", (new_value, admission_number))
    elif option == 5:
        new_value = input("Enter the updated stream: ")
        cursor.execute("UPDATE STUDENT_DETAILS SET STREAM = %s WHERE ADMISSION_NUMBER = %s", (new_value, admission_number))
    else:
        print("Invalid option.")
        db.close()
        return

    db.commit()
    print("Student data updated successfully.")
        
def view_student():
    print("******************* VIEW STUDENT DETAILS ******************")
    
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM STUDENT_DETAILS")
    results = cursor.fetchall()

    if results:
        table = PrettyTable()
        table.field_names = ["ADMISSION_NUMBER", "NAME", "GENDER", "PHONE_NUMBER", "EMAIL", "STREAM", "MARKS"]
        for row in results:
            table.add_row(row)
        
        print(table)
   
    db.close()

def add_student():
    print("***************** ADD STUDENT DETAILS ******************")
    
    admission_number = int(input("Enter admission number: "))
    name = input("Enter name: ")
    gender = input("Enter gender:(F/M) ")
    phone_number = input("Enter phone number:(9 digits) ")
    email = input("Enter email: ")
    stream = input("Enter stream:(Science, Commerce, Humanities) ")
    marks = int(input("Enter marks (out of 600): "))
    
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO STUDENT_DETAILS (ADMISSION_NUMBER, NAME, GENDER, PHONE_NUMBER, EMAIL, STREAM, MARKS) VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (admission_number, name, gender, phone_number, email, stream, marks)
    )
    db.commit()
    print("Student data added successfully.")
    cursor.execute("SELECT * FROM STUDENT_DETAILS")
    db.close()

def delete_student():
    print("***************** DELETE STUDENT DETAILS *****************")
    name = input("Enter name to delete student details: ")
    
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM STUDENT_DETAILS WHERE NAME = %s", (name,))
    db.commit()
    print("Student data deleted successfully.")
    cursor.execute("SELECT * FROM STUDENT_DETAILS")
    db.close()
def health_student():
    name = input("Enter Student Admission Number: ")
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM HEALTH WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name))
    results = cursor.fetchall()
    
    if results:
        table = PrettyTable()
        table.field_names = ["ADMISSION_NUMBER", "HEIGHT", "WEIGHT", "BLOOD_TYPE"]

        for row in results:
            table.add_row(row)
        
        print(table)
    else:
        print("Please enter a valid name")
    db.close()
    
def admin():
    while True:
        print("------------------------------------------------------------------------")
        print("*************** WELCOME TO STUDENT MANAGEMENT DATABASE *****************")
        print("------------------------------------------------------------------------")
        print('''
1. Add Student Details
2. Update Student Details
3. Delete Student Details
4. View Database
5. Search Database
6. Exit''')
        
        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_student()
        elif choice == 2:
            update_details()
        elif choice == 3:
            delete_student()
        elif choice == 4:
            view_student()
        elif choice == 5:
            search_student()
        elif choice == 6:
            print("DATABASE CLOSING....")
            break  
        else:
            print("Invalid input.")

def fee_details():
    db = connect_to_db()
    name = input("Enter Student Admission Number: ")
    cursor = db.cursor()
    
    
    db.close()


    

def user():
    print("------------------------------------------------------------------------")
    print("***************** STUDENT DETAILS ***********************")
    print("------------------------------------------------------------------------")

    name = input("Enter your Admission Number: ")
    
    db = connect_to_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM GRADES WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name))
    results = cursor.fetchall()
    
    if results:
        table = PrettyTable()
        table.field_names = ["ADMISSION_NUMBER", "SUBJECT", "TERM_1_EXAM", "TERM_2_EXAM", "FINAL_TERM", "TOTAL_AVG"]

        for row in results:
            table.add_row(row)
        print("***********************GRADES***********************")
        print(table)
    print("")
    print("")
    print("")
    cursor.execute("SELECT * FROM HEALTH WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name))
    results = cursor.fetchall()
    
    if results:
        table = PrettyTable()
        table.field_names = ["ADMISSION_NUMBER", "HEIGHT", "WEIGHT", "BLOOD_TYPE"]

        for row in results:
            table.add_row(row)

        print("***********************HEALTH RECORD***********************")
        print(table)
    else:
        print("Please enter a valid name")
    print("")
    print("")
    print("")
    print("***********************FEE STATUS***********************")
    cursor.execute("SELECT TOTAL_FEE, PAID_AMOUNT, DUE_DATE FROM FEE_DETAILS WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name))
    result = cursor.fetchone()

    if result:
        print(f"Total Fee: {result[0]}")
        print(f"Paid Amount: {result[1]}")
        print(f"Due Date: {result[2] if result[2] else 'No Dues'}")
    else:
        print("Fee details not found.")

    print("")
    print("")
    print("")
    print("***********************EXTRA-CURRICULAR ACTIVITIES***********************")
    cursor.execute("SELECT ACTIVITY_NAME, PARTICIPATION_DATE, ACHIEVEMENT FROM ACTIVITIES WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name)) 
    results = cursor.fetchall()
    if results:
        table = PrettyTable()
        table.field_names = ["Activity Name", "Participation Date", "Achievement"]
        for row in results:
            table.add_row(row)
        print(table)
    else:
        print("No activities found.")
    print("")
    print("")
    print("")
    print("***********************LIBRARY DETAILS***********************")    
    cursor.execute("SELECT BOOK_NAME, ISSUE_DATE, RETURN_DATE FROM LIBRARY WHERE ADMISSION_NUMBER LIKE '%{}%'".format(name))
    results = cursor.fetchall()

    if results:
        print("Library Records:")
        table = PrettyTable()
        table.field_names = ["Book Name", "Issue Date", "Return Date"]
        for row in results:
            table.add_row(row)
        print(table)
    else:
        print("No library records found.")
    db.close()

        
   
def main_menu():
    global x 
    x=0
    while True:
        print("************** WELCOME TO STUDENT MANAGEMENT SYSTEM *****************")
        choice=input("Are you a Student or Teacher? (For teacher-T, student-S): ")
        if choice=='T' or choice=='t':
            studuser={'Doreen':'1234'}
            username=input("Enter your username: ")
            passw=input("Enter your password: ")
            if username in studuser:
                if studuser[username] == passw:  
                    x = 1
                    print("CORRECT PASSWORD")
                    break
            else:
                print("Please enter valid username or password")
        elif choice=='S'or choice=='s':
            studuser={'Doreen':'1234'}
            username=input("Enter your username: ")
            passw=input("Enter your password: ")
            if username in studuser:
                if studuser[username] == passw:  
                    x = 2
                    print("CORRECT PASSWORD")
                    break
            else:
                print("Please enter valid username or password")
        else:
            print("INCORRECT CHOICE")
main_menu()

if x==1:
    admin()

if x==2:
    user()



