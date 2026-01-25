import sqlite3

#connect to Database

connection = sqlite3.connect('studenttracker.db')

#Enable foreign key support
connection.execute("PRAGMA foreign_keys = ON;")

#cursor to make SQL commands

cursor = connection.cursor()
#cursor will execute the SQL commands to create tables

#create table "students"
cursor.execute('''CREATE TABLE IF NOT EXISTS students(
               student_id INTEGER PRIMARY KEY AUTOINCREMENT,
               first_name TEXT NOT NULL,
               last_name TEXT NOT NULL,
               email TEXT UNIQUE, 
               enrollment_date DATE)''')

#create table "courses"
cursor.execute('''CREATE TABLE IF NOT EXISTS courses(
               course_id INTEGER PRIMARY KEY AUTOINCREMENT, 
               course_name TEXT NOT NULL UNIQUE,
               course_description TEXT NOT NULL,
               credits INTEGER)''')

#create table "grades"
cursor.execute('''CREATE TABLE IF NOT EXISTS grades(
               grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
               student_id INTEGER, 
               course_id INTEGER, 
               grade REAL, 
               submission_date DATETIME,
               FOREIGN KEY (student_id) REFERENCES students(student_id), 
               FOREIGN KEY (course_id) REFERENCES courses(course_id))''')

#Insert sample data into tables
""" cursor.execute("INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES ('Emilia', 'Flores', 'emilyflo@example.com', '2023-09-01')")

cursor.execute("INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES ('Helena', 'Flores', 'helenaflo@example.com', '2024-09-01')")

cursor.execute(
    "INSERT INTO courses (course_name, course_description, credits) VALUES ('Calculus', 'Derivatives and Integrals', 3)")
cursor.execute( 
    "INSERT INTO courses (course_name, course_description, credits) VALUES ('Physics', 'Mechanics and Thermodynamics', 4)")

cursor.execute(
    "INSERT INTO grades (student_id, course_id, grade, submission_date) VALUES (1, 1, 93.6, '2024-10-15 10:30:00')"
)

cursor.execute(
    "INSERT INTO grades (student_id, course_id, grade, submission_date) VALUES (2, 1, 83.5, '2024-10-15 10:30:00')"
) """

def user_menu():
    #This function displays the user menu. The user can select options to perform different actions.
    print(f'\n === Welcome to Student Tracker ===')
    print(f'1. Add student')
    print(f'2. View students')
    print(f'3. Add course')
    print(f'4. Add grade')
    print(f'5. View grades')
    print(f'6. View courses')
    print(f'7. Exit')

while True: 
    #While the user does not exit the program, display the menu and prompt for input
    user_menu()
    choice = input(f'Select an Option (1-7): ')
    
    if choice == '1':
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        email = input("Enter email: ")
        enrollment_date = input("Enter enrollment date (YYYY-MM-DD): ")
        cursor.execute("INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES (?, ?, ?, ?)", 
                       (first_name, last_name, email, enrollment_date))
        connection.commit()
        print("Student added successfully.")
        
    elif choice == '2':
      cursor.execute("""
          SELECT 
              first_name as "First Name",
              last_name as "Last Name",
              email as "Email",
              enrollment_date as "Enrollment Date"
          FROM students 
      """)
      
      results = cursor.fetchall()
      
      if not results:
          print("No students found.")
      else:
          print("\nFirst Name | Last Name | Email | Enrollment Date")
          print("-" * 50)
          for row in results:
              print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
            
    elif choice == '3':
      course_name = input("Enter course name: ")
      course_description = input("Enter course description: ")
      credits = int(input("Enter credits: "))

      try:
          cursor.execute(
              "INSERT INTO courses (course_name, course_description, credits) VALUES (?, ?, ?)",
              (course_name, course_description, credits)
          )
          connection.commit()
          print("Course added successfully.")

      except sqlite3.IntegrityError as e:
          print("Error: This course already exists.")
        
    elif choice == '4':
        student_id = int(input("Enter student ID: "))
        course_id = int(input("Enter course ID: "))
        grade = float(input("Enter grade: "))
        submission_date = input("Enter submission date (YYYY-MM-DD): ")
        cursor.execute("INSERT INTO grades (student_id, course_id, grade, submission_date) VALUES (?, ?, ?, ?)", 
                       (student_id, course_id, grade, submission_date))
        connection.commit()
        print("Grade added successfully.")

    elif choice == '5':
      cursor.execute("""
          SELECT 
              students.first_name,
              students.last_name,
              courses.course_name,
              grades.grade,
              grades.submission_date
          FROM grades
          JOIN students ON grades.student_id = students.student_id
          JOIN courses ON grades.course_id = courses.course_id
      """)
      
      results = cursor.fetchall()
      
      if not results:
          print("No grades found.")
      else:
          print("\nStudent | Course | Grade | Date")
          print("-" * 50)
          for row in results:
              print(f"{row[0]} {row[1]} | {row[2]} | {row[3]} | {row[4]}")
    
    elif choice == '6':
      cursor.execute("""
          SELECT 
              course_name as "Course Name",
              course_description as "Course Description",
              credits as "Credits"
          FROM courses 
      """)
      
      results = cursor.fetchall()
      
      if not results:
          print("No courses found.")
      else:
          print("\nCourse Name | Course Description | Credits")
          print("-" * 50)
          for row in results:
              print(f"{row[0]} | {row[1]} | {row[2]}")

    elif choice == '7':
        print("Exiting the program.")
        break
        
    else:
        print("Invalid choice. Please try again.")

#close the connection
connection.close()

