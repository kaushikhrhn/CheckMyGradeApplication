import csv
import hashlib
import statistics
import os

class Professor:
    def __init__(self, prof_id, prof_name, prof_email, prof_rank, prof_course_id):
        self.prof_id = prof_id
        self.prof_name = prof_name
        self.prof_email = prof_email
        self.prof_rank = prof_rank
        self.prof_course_id = prof_course_id

    def display_professor(self):
        return f"Professor ID: {self.prof_id}, Name: {self.prof_name}, Email: {self.prof_email}, Rank: {self.prof_rank}, Course ID: {self.prof_course_id}"
        
    def show_course_details_by_professor(self):
        return f"Professor {self.prof_name} teaches Course ID: {self.prof_course_id}"

class Course:
    def __init__(self, course_id, course_name, course_credits, course_description):
        self.course_id = course_id
        self.course_name = course_name
        self.course_credits = course_credits
        self.course_description = course_description

    def display_course(self):
        return f"Course ID: {self.course_id}, Name: {self.course_name}, Credits: {self.course_credits}, Description: {self.course_description}"
    
    def add_new_course(self, course_id, course_name, course_credits, course_description):
        self.course_id = course_id
        self.course_name = course_name
        self.course_credits = course_credits
        self.course_description = course_description
    
class Student:
    def __init__(self, student_id, student_first_name, student_last_name, student_course_id, student_marks, student_grades):
        self.student_id = student_id
        self.student_first_name = student_first_name
        self.student_last_name = student_last_name
        self.student_course_id = student_course_id
        self.student_marks = student_marks
        self.student_grades = student_grades

    def display_student_records(self):
        return f"Student ID: {self.student_id}, Name: {self.student_first_name} {self.student_last_name}, Course ID: {self.student_course_id}, Marks: {self.student_marks}, Grades: {self.student_grades}"
    
    def check_student_grades(self):
        return self.student_grades

    def check_student_marks(self):
        return self.student_marks

class LoginUser:
    def __init__(self, username, password, role="user"):
        self.username = username
        self.password = password
        self.role = role
    
    def login(self, username, password):
        if self.username == username and self.password == password:
            return True
        else:
            return False

    def logout(self):
        return "User logged out successfully"

    def change_password(self, new_password):
        self.password = new_password
        return "Password changed successfully"

    @staticmethod
    def encrypt_password(password):
        """Encrypt password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def decrypt_password(self, encrypted_password):
        return "Decryption not possible with SHA-256"
    

class Grades:
    def __init__(self, student_id, course_id, grade):
        self.student_id = student_id
        self.course_id = course_id
        self.grade = grade
    
    def display_grades(self):
        return f"Student ID: {self.student_id}, Course ID: {self.course_id}, Grade: {self.grade}"
    
    def add_grade(self, student_id, course_id, grade):
        self.student_id = student_id
        self.course_id = course_id
        self.grade = grade
    
    def modify_grade(self, student_id = None, course_id = None, grade = None):
        if student_id:
            self.student_id = student_id
        if course_id:
            self.course_id = course_id
        if grade:
            self.grade = grade

class CheckMyGrade:
    def __init__(self):
        self.students_file = "students.csv"
        self.professors_file = "professors.csv"
        self.courses_file = "course.csv"
        self.login_file = "login.csv"
        self.grades_file = "grades.csv"
        
        # Initialize CSV files with headers if they don't exist
        self._initialize_csv_files()
    
    def _initialize_csv_files(self):
        """Initialize CSV files with appropriate headers"""
        # Students CSV
        if not os.path.exists(self.students_file) or os.path.getsize(self.students_file) == 0:
            with open(self.students_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['student_id', 'first_name', 'last_name', 'course_id', 'marks', 'grades'])
        
        # Professors CSV
        if not os.path.exists(self.professors_file) or os.path.getsize(self.professors_file) == 0:
            with open(self.professors_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['prof_id', 'prof_name', 'prof_email', 'prof_rank', 'prof_course_id'])
        
        # Courses CSV
        if not os.path.exists(self.courses_file) or os.path.getsize(self.courses_file) == 0:
            with open(self.courses_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['course_id', 'course_name', 'course_credits', 'course_description'])
        
        # Login CSV
        if not os.path.exists(self.login_file) or os.path.getsize(self.login_file) == 0:
            with open(self.login_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['username', 'password', 'role'])
        
        # Grades CSV
        if not os.path.exists(self.grades_file) or os.path.getsize(self.grades_file) == 0:
            with open(self.grades_file, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['student_id', 'course_id', 'grade'])
    
    # Requirement: Student_id/course_id/professor_id must be unique and not null
    def _is_unique_id(self, entity_type, entity_id):
        filename = ""        
        id_column = 0        
        
        # Determine which CSV file to check
        if entity_type == "student":
            filename = self.students_file      
            id_column = 0                      
        elif entity_type == "professor":
            filename = self.professors_file    
            id_column = 0                      
        elif entity_type == "course":
            filename = self.courses_file       
            id_column = 0                      
        else:
            return False
        
        try:
            # Open the CSV file in read mode
            with open(filename, 'r') as file:
                reader = csv.reader(file)
                # Skip header row
                next(reader)
                # Iterate through each data row in the CSV file
                for row in reader:
                    # if the ID in the first column matches the ID we're checking, it's not unique
                    if row and row[id_column] == str(entity_id):
                        return False
                # If we're here, that means they are unique
                return True
                
        # Exception handling
        except FileNotFoundError:
            return True
    
    # Adding Students
    def add_student(self, student_id, first_name, last_name, course_id, marks, grades):
        if not student_id or student_id.strip() == "":
            raise ValueError("Student ID cannot be null or empty")
        
        if not self._is_unique_id("student", student_id):
            raise ValueError(f"Student ID {student_id} already exists")
        
        student = Student(student_id, first_name, last_name, course_id, marks, grades)
        
        # appending to the CSV file
        with open(self.students_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([student_id, first_name, last_name, course_id, marks, grades])
        
        return student

    # Deleting Student based on student ID
    def delete_student(self, student_id):
        students = self._read_all_students()
        updated_students = [s for s in students if s[0] != student_id]
        
        if len(students) == len(updated_students):
            raise ValueError(f"Student with ID {student_id} not found")
        
        self._write_all_students(updated_students)
        return f"Student {student_id} deleted successfully"
    
    # Modifying Student
    def modify_student(self, student_id, first_name=None, last_name=None, course_id=None, marks=None, grades=None):
        """Modify student details"""
        students = self._read_all_students()
        found = False
        
        for i, student in enumerate(students):
            if student[0] == student_id:
                found = True
                students[i] = [
                    student_id,
                    # if new value is provided, modify using that value. Or else, we just keep the existing value
                    first_name if first_name is not None else student[1],
                    last_name if last_name is not None else student[2],
                    course_id if course_id is not None else student[3],
                    marks if marks is not None else student[4],
                    grades if grades is not None else student[5]
                ]
                break
        
        if not found:
            raise ValueError(f"Student with ID {student_id} not found")
        
        self._write_all_students(students)
        return f"Student {student_id} modified successfully"
    
    # Requirement: You must a way to search the records specified by user
    def search_students(self, search_term):
        students = self._read_all_students()
        results = []
        for student in students:
            if search_term.lower() in student[0].lower():
                results.append(student)
        return results
    
    # Requirement: You must have a way to sort the records
    def sort_students(self, reverse=False):
        students = self._read_all_students()
        # Sort by student_id 
        students.sort(key=lambda x: x[0], reverse=reverse)
        return students
    
    # This function is for reading from students.csv file
    def _read_all_students(self):
        students = []
        try:
            with open(self.students_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                students = list(reader)
        except FileNotFoundError:
            pass
        return students
    
    # This function is for writing to the CSV file (students.csv)
    def _write_all_students(self, students):
        with open(self.students_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['student_id', 'first_name', 'last_name', 'course_id', 'marks', 'grades'])
            writer.writerows(students)
    
    # Professor Util
    def add_professor(self, prof_id, prof_name, prof_email, prof_rank, prof_course_id):
        """Add a new professor with unique ID validation"""
        if not prof_id or prof_id.strip() == "":
            raise ValueError("Professor ID cannot be null or empty")
        
        if not self._is_unique_id("professor", prof_id):
            raise ValueError(f"Professor ID {prof_id} already exists")
        
        professor = Professor(prof_id, prof_name, prof_email, prof_rank, prof_course_id)
        
        with open(self.professors_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([prof_id, prof_name, prof_email, prof_rank, prof_course_id])
        
        return professor
    
    def delete_professor(self, prof_id):
        """Delete a professor by ID"""
        professors = self._read_all_professors()
        updated_professors = [p for p in professors if p[0] != prof_id]
        
        if len(professors) == len(updated_professors):
            raise ValueError(f"Professor with ID {prof_id} not found")
        
        self._write_all_professors(updated_professors)
        return f"Professor {prof_id} deleted successfully"
    
    def modify_professor(self, prof_id, prof_name=None, prof_email=None, prof_rank=None, prof_course_id=None):
        """Modify professor details"""
        professors = self._read_all_professors()
        found = False
        
        for i, professor in enumerate(professors):
            if professor[0] == prof_id:
                found = True
                professors[i] = [
                    prof_id,
                    prof_name if prof_name is not None else professor[1],
                    prof_email if prof_email is not None else professor[2],
                    prof_rank if prof_rank is not None else professor[3],
                    prof_course_id if prof_course_id is not None else professor[4]
                ]
                break
        
        if not found:
            raise ValueError(f"Professor with ID {prof_id} not found")
        
        self._write_all_professors(professors)
        return f"Professor {prof_id} modified successfully"
    
    def search_professors(self, search_term):
        """Search professors by prof_id only"""
        professors = self._read_all_professors()
        results = []
        
        for professor in professors:
            # Only search by prof_id (case-insensitive partial matching)
            if search_term.lower() in professor[0].lower():
                results.append(professor)
        
        return results
    
    def sort_professors(self, reverse=False):
        """Sort professors by prof_id only"""
        professors = self._read_all_professors()
        
        # Sort by prof_id
        professors.sort(key=lambda x: x[0], reverse=reverse)
        
        return professors
    
    def _read_all_professors(self):
        """Read all professors from CSV"""
        professors = []
        try:
            with open(self.professors_file, 'r') as file:
                reader = csv.reader(file)
                # Don't want to read header row
                next(reader)
                professors = list(reader)
        except FileNotFoundError:
            pass
        return professors
    
    # Writing to CSV file
    def _write_all_professors(self, professors):
        with open(self.professors_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['prof_id', 'prof_name', 'prof_email', 'prof_rank', 'prof_course_id'])
            writer.writerows(professors)
    
    # Course Util
    def add_course(self, course_id, course_name, course_credits, course_description):
        """Add a new course with unique ID validation"""
        if not course_id or course_id.strip() == "":
            raise ValueError("Course ID cannot be null or empty")
        
        if not self._is_unique_id("course", course_id):
            raise ValueError(f"Course ID {course_id} already exists")
        
        course = Course(course_id, course_name, course_credits, course_description)
        
        with open(self.courses_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([course_id, course_name, course_credits, course_description])
        
        return course
    
    def delete_course(self, course_id):
        """Delete a course by ID"""
        courses = self._read_all_courses()
        updated_courses = [c for c in courses if c[0] != course_id]
        
        if len(courses) == len(updated_courses):
            raise ValueError(f"Course with ID {course_id} not found")
        
        self._write_all_courses(updated_courses)
        return f"Course {course_id} deleted successfully"
    
    def modify_course(self, course_id, course_name=None, course_credits=None, course_description=None):
        """Modify course details"""
        courses = self._read_all_courses()
        found = False
        
        for i, course in enumerate(courses):
            if course[0] == course_id:
                found = True
                courses[i] = [
                    course_id,
                    course_name if course_name is not None else course[1],
                    course_credits if course_credits is not None else course[2],
                    course_description if course_description is not None else course[3]
                ]
                break
        
        if not found:
            raise ValueError(f"Course with ID {course_id} not found")
        
        self._write_all_courses(courses)
        return f"Course {course_id} modified successfully"
    
    def search_courses(self, search_term):
        """Search courses by course_id only"""
        courses = self._read_all_courses()
        results = []
        
        for course in courses:
            if search_term.lower() in course[0].lower():
                results.append(course)
        
        return results
    
    def sort_courses(self, reverse=False):
        """Sort courses by course_id only"""
        courses = self._read_all_courses()
        courses.sort(key=lambda x: x[0], reverse=reverse)
        return courses
    
    def _read_all_courses(self):
        """Read all courses from CSV"""
        courses = []
        try:
            with open(self.courses_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                courses = list(reader)
        except FileNotFoundError:
            pass
        return courses
    
    def _write_all_courses(self, courses):
        """Write all courses to CSV"""
        with open(self.courses_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['course_id', 'course_name', 'course_credits', 'course_description'])
            writer.writerows(courses)
    
    # Login User
    def add_login_user(self, username, password, role="user"):
        """Add a new login user with encrypted password and role"""
        if not username or username.strip() == "":
            raise ValueError("Username cannot be null or empty")
        
        # Check if username already exists
        if self._user_exists(username):
            raise ValueError(f"Username {username} already exists")
        
        encrypted_password = LoginUser.encrypt_password(password)
        
        with open(self.login_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([username, encrypted_password, role])
        
        return f"User {username} with role {role} added successfully"
    
    def authenticate_user(self, username, password):
        """Authenticate user with encrypted password and return role"""
        encrypted_password = LoginUser.encrypt_password(password)
        
        try:
            with open(self.login_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if row and row[0] == username and row[1] == encrypted_password:
                        # Return tuple (success, role) - handle both old and new format
                        role = row[2] if len(row) > 2 else "user"
                        return True, role
        except FileNotFoundError:
            return False, None
        
        return False, None
    
    def change_user_password(self, username, new_password):
        """Change user password"""
        users = self._read_all_users()
        found = False
        
        encrypted_new_password = LoginUser.encrypt_password(new_password)
        
        for i, user in enumerate(users):
            if user[0] == username:
                found = True
                # Preserve role when updating password
                role = user[2] if len(user) > 2 else "user"
                users[i] = [username, encrypted_new_password, role]
                break
        
        if not found:
            raise ValueError(f"User {username} not found")
        
        self._write_all_users(users)
        return f"Password changed for user {username}"
    
    def _user_exists(self, username):
        """Check if username already exists"""
        try:
            with open(self.login_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if row and row[0] == username:
                        return True
        except FileNotFoundError:
            pass
        return False
    
    def _read_all_users(self):
        """Read all users from CSV"""
        users = []
        try:
            with open(self.login_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                users = list(reader)
        except FileNotFoundError:
            pass
        return users
    
    def _write_all_users(self, users):
        """Write all users to CSV"""
        with open(self.login_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['username', 'password', 'role'])
            writer.writerows(users)
    
    # GRADES MANAGEMENT
    def add_grade(self, student_id, course_id, grade):
        """Add a grade for a student in a course"""
        with open(self.grades_file, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([student_id, course_id, grade])
        
        return f"Grade {grade} added for student {student_id} in course {course_id}"
    
    def get_student_grades(self, student_id):
        """Get all grades for a specific student"""
        grades = []
        try:
            with open(self.grades_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if row and row[0] == student_id:
                        grades.append(row)
        except FileNotFoundError:
            pass
        return grades
    
    def get_course_grades(self, course_id):
        """Get all grades for a specific course"""
        grades = []
        try:
            with open(self.grades_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if row and row[1] == course_id:
                        grades.append(row)
        except FileNotFoundError:
            pass
        return grades
    
    def calculate_student_average(self, student_id):
        """Calculate average grade for a student"""
        grades = self.get_student_grades(student_id)
        if not grades:
            return 0
        
        numeric_grades = []
        for grade in grades:
            try:
                numeric_grades.append(float(grade[2]))
            except (ValueError, IndexError):
                continue
        
        if numeric_grades:
            return statistics.mean(numeric_grades)
        return 0
    
    def calculate_course_statistics(self, course_id):
        grades = self.get_course_grades(course_id)
        if not grades:
            return {"count": 0, "average": 0, "median": 0, "min": 0, "max": 0}
        
        numeric_grades = []
        for grade in grades:
            try:
                numeric_grades.append(float(grade[2]))
            except (ValueError, IndexError):
                continue
        
        if numeric_grades:
            return {
                "count": len(numeric_grades),
                "average": statistics.mean(numeric_grades),
                "median": statistics.median(numeric_grades),
                "min": min(numeric_grades),
                "max": max(numeric_grades)
            }
        return {"count": 0, "average": 0, "median": 0, "min": 0, "max": 0}
    
    # UTILITY METHODS - Leverage individual class display methods
    def display_all_students(self):
        """Display all students using Student class display method"""
        students_data = self._read_all_students()
        if not students_data:
            return "No students found"
        
        result = "All Students:\n"
        for student_data in students_data:
            # Create Student object and use its display method
            student = Student(student_data[0], student_data[1], student_data[2], 
                            student_data[3], student_data[4], student_data[5])
            result += student.display_student_records() + "\n"
        return result
    
    def display_all_professors(self):
        """Display all professors using Professor class display method"""
        professors_data = self._read_all_professors()
        if not professors_data:
            return "No professors found"
        
        result = "All Professors:\n"
        for prof_data in professors_data:
            # Create Professor object and use its display method
            professor = Professor(prof_data[0], prof_data[1], prof_data[2], 
                                prof_data[3], prof_data[4])
            result += professor.display_professor() + "\n"
        return result
    
    def display_all_courses(self):
        """Display all courses using Course class display method"""
        courses_data = self._read_all_courses()
        if not courses_data:
            return "No courses found"
        
        result = "All Courses:\n"
        for course_data in courses_data:
            # Create Course object and use its display method
            course = Course(course_data[0], course_data[1], course_data[2], course_data[3])
            result += course.display_course() + "\n"
        return result

"""
For the Main Menu, once user logs in successfully, they can access different managements systems.
For Student, Professor, and Course roles, the users can performing adding, deleting, modifying, along with searching and sorting of the records.

They can also Search and Sort, Display Grade Stats based on course ID and Display All records. 
"""

def main_menu():
    """Main menu system for CheckMyGrade application"""
    grade_system = CheckMyGrade()
    
    def print_main_menu():
        print("         Welcome to CheckMyGrade Application         ")
        print("-"*50)
        print("1. Login")
        print("2. Student Management")
        print("3. Professor Management") 
        print("4. Course Management")
        print("5. Grade Management")
        print("6. User Management")
        print("7. Display All Records")
        print("0. Exit")
        print("-"*50)
    
    # Login Menu Option
    def login_menu():
        print("\n--- LOGIN ---")
        username = input("Enter username: ")
        password = input("Enter password: ")
        
        # Authenticate user (using encrypting password for comparison)
        success, role = grade_system.authenticate_user(username, password)
        if success:
            print(f"Login successful! Welcome, {username} (Role: {role})")
            return True, role
        else:
            print("Invalid credentials!")
            return False, None
    
    # Student Menu Option
    def student_menu():
        while True:
            print("\n--- STUDENT MANAGEMENT ---")
            print("1. Add Student")
            print("2. Delete Student")
            print("3. Modify Student")
            print("4. View All Students")
            print("5. Search Students")
            print("6. Sort Students")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")
            
            # if user wants to add student
            if choice == "1":
                try:
                    student_id = input("Enter Student ID: ")
                    first_name = input("Enter First Name: ")
                    last_name = input("Enter Last Name: ")
                    course_id = input("Enter Course ID: ")
                    marks = input("Enter Marks: ")
                    grades = input("Enter Grades: ")
                    
                    grade_system.add_student(student_id, first_name, last_name, course_id, marks, grades)
                    print(f"Student {student_id} added successfully!")
                except Exception as e:
                    print(f"Error: {e}")
            
            # if user wants to delete student
            elif choice == "2":
                try:
                    student_id = input("Enter Student ID to delete: ")
                    result = grade_system.delete_student(student_id)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")

            # if user wants to modify student
            elif choice == "3":
                try:
                    student_id = input("Enter Student ID to modify: ")
                    print("Leave blank to keep current value:")
                    first_name = input("First Name: ") or None
                    last_name = input("Last Name: ") or None
                    course_id = input("Course ID: ") or None
                    marks = input("Marks: ") or None
                    grades = input("Grades: ") or None
                    
                    result = grade_system.modify_student(student_id, first_name, last_name, course_id, marks, grades)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")

            # To display all the students
            elif choice == "4":
                print(grade_system.display_all_students())
            
            # Search Students
            elif choice == "5":
                search_term = input("Enter student ID to search: ")
                results = grade_system.search_students(search_term)
                if results:
                    for student in results:
                        print(f"ID: {student[0]}, Name: {student[1]} {student[2]}, Course: {student[3]}, Marks: {student[4]}, Grade: {student[5]}")
                else:
                    print("No students found.")
            
            # sort Students
            elif choice == "6":
                reverse_order = input("Reverse order? (y/n): ").lower() == 'y'
                sorted_students = grade_system.sort_students(reverse_order)
                for student in sorted_students:
                    print(f"ID: {student[0]}, Name: {student[1]} {student[2]}, Course: {student[3]}, Marks: {student[4]}, Grade: {student[5]}")
            
            # Back to Main Menu
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    # Professor Menu Option
    def professor_menu():
        while True:
            print("\n--- PROFESSOR MANAGEMENT ---")
            print("1. Add Professor")
            print("2. Delete Professor")
            print("3. Modify Professor")
            print("4. View All Professors")
            print("5. Search Professors")
            print("6. Sort Professors")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")
            
            # Adding new professor
            if choice == "1":
                try:
                    prof_id = input("Enter Professor ID: ")
                    prof_name = input("Enter Professor Name: ")
                    prof_email = input("Enter Professor Email: ")
                    prof_rank = input("Enter Professor Rank: ")
                    prof_course_id = input("Enter Course ID: ")
                    
                    grade_system.add_professor(prof_id, prof_name, prof_email, prof_rank, prof_course_id)
                    print(f"Professor {prof_id} added successfully!")
                except Exception as e:
                    print(f"Error: {e}")
            
            # Deleting professor
            elif choice == "2":
                try:
                    prof_id = input("Enter Professor ID to delete: ")
                    result = grade_system.delete_professor(prof_id)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")
            
            # Modifying professor
            elif choice == "3":
                try:
                    prof_id = input("Enter Professor ID to modify: ")
                    print("Leave blank to keep current value:")
                    prof_name = input("Professor Name: ") or None
                    prof_email = input("Professor Email: ") or None
                    prof_rank = input("Professor Rank: ") or None
                    prof_course_id = input("Course ID: ") or None
                    
                    result = grade_system.modify_professor(prof_id, prof_name, prof_email, prof_rank, prof_course_id)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")
            
            # Displaying all professors
            elif choice == "4":
                print(grade_system.display_all_professors())

            # Searching professors
            elif choice == "5":
                search_term = input("Enter professor ID to search: ")
                results = grade_system.search_professors(search_term)
                if results:
                    for prof in results:
                        print(f"ID: {prof[0]}, Name: {prof[1]}, Email: {prof[2]}, Rank: {prof[3]}, Course: {prof[4]}")
                else:
                    print("No professors found.")
            
            # Sorting professors
            elif choice == "6":
                reverse_order = input("Reverse order? (y/n): ").lower() == 'y'
                sorted_professors = grade_system.sort_professors(reverse_order)
                for prof in sorted_professors:
                    print(f"ID: {prof[0]}, Name: {prof[1]}, Email: {prof[2]}, Rank: {prof[3]}, Course: {prof[4]}")
            
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    # Course Menu Option
    def course_menu():
        while True:
            print("\n--- COURSE MANAGEMENT ---")
            print("1. Add Course")
            print("2. Delete Course")
            print("3. Modify Course")
            print("4. View All Courses")
            print("5. Search Courses")
            print("6. Sort Courses")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")

            # Adding new course
            if choice == "1":
                try:
                    course_id = input("Enter Course ID: ")
                    course_name = input("Enter Course Name: ")
                    course_credits = input("Enter Course Credits: ")
                    course_description = input("Enter Course Description: ")
                    
                    grade_system.add_course(course_id, course_name, course_credits, course_description)
                    print(f"Course {course_id} added successfully!")
                except Exception as e:
                    print(f"Error: {e}")

            # Deleting course
            elif choice == "2":
                try:
                    course_id = input("Enter Course ID to delete: ")
                    result = grade_system.delete_course(course_id)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")
            
            # Modifying course
            elif choice == "3":
                try:
                    course_id = input("Enter Course ID to modify: ")
                    print("Leave blank to keep current value:")
                    course_name = input("Course Name: ") or None
                    course_credits = input("Course Credits: ") or None
                    course_description = input("Course Description: ") or None
                    
                    result = grade_system.modify_course(course_id, course_name, course_credits, course_description)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")

            # Displaying all of the courses
            elif choice == "4":
                print(grade_system.display_all_courses())
            
            # Searching courses
            elif choice == "5":
                search_term = input("Enter course ID to search: ")
                results = grade_system.search_courses(search_term)
                if results:
                    for course in results:
                        print(f"ID: {course[0]}, Name: {course[1]}, Credits: {course[2]}, Description: {course[3]}")
                else:
                    print("No courses found.")
            
            # Sorting courses based on course_id
            elif choice == "6":
                reverse_order = input("Reverse order? (y/n): ").lower() == 'y'
                sorted_courses = grade_system.sort_courses(reverse_order)
                for course in sorted_courses:
                    print(f"ID: {course[0]}, Name: {course[1]}, Credits: {course[2]}, Description: {course[3]}")
            
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    def grade_menu():
        while True:
            print("\n--- GRADE MANAGEMENT ---")
            print("1. Add Grade")
            print("2. View Student Grades")
            print("3. View Course Grades")
            print("4. Calculate Student Average")
            print("5. Course Average & Median")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")
            
            # Adding grade for the student
            if choice == "1":
                try:
                    student_id = input("Enter Student ID: ")
                    course_id = input("Enter Course ID: ")
                    grade = input("Enter Grade: ")
                    
                    result = grade_system.add_grade(student_id, course_id, grade)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")
            
            # Viewing student grades based on student_id
            elif choice == "2":
                student_id = input("Enter Student ID: ")
                grades = grade_system.get_student_grades(student_id)
                if grades:
                    print(f"Grades for Student {student_id}:")
                    for grade in grades:
                        print(f"Course: {grade[1]}, Grade: {grade[2]}")
                else:
                    print("No grades found for this student.")
            
            # Viewing course grades based on course_id
            elif choice == "3":
                course_id = input("Enter Course ID: ")
                grades = grade_system.get_course_grades(course_id)
                if grades:
                    print(f"Grades for Course {course_id}:")
                    for grade in grades:
                        print(f"Student: {grade[0]}, Grade: {grade[2]}")
                else:
                    print("No grades found for this course.")
            
            # Calculating student average grade
            elif choice == "4":
                student_id = input("Enter Student ID: ")
                average = grade_system.calculate_student_average(student_id)
                print(f"Average grade for Student {student_id}: {average:.2f}")
            
            # Course average and median based on course_id
            elif choice == "5":
                course_id = input("Enter Course ID: ")
                stats = grade_system.calculate_course_statistics(course_id)
                print(f"Course {course_id} Grade Summary:")
                print(f"Number of Students: {stats['count']}")
                print(f"Average Grade: {stats['average']:.2f}")
                print(f"Median Grade: {stats['median']:.2f}")
            
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    # User Management Menu
    def user_menu():
        while True:
            print("\n--- USER MANAGEMENT ---")
            print("1. Add New User")
            print("2. Change Password")
            print("3. Test Authentication")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")
            
            # Adding new user
            if choice == "1":
                try:
                    username = input("Enter username: ")
                    password = input("Enter password: ")
                    role = input("Enter role (default: user): ").strip() or "user"
                    
                    result = grade_system.add_login_user(username, password, role)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")

            # Changing user password
            elif choice == "2":
                try:
                    username = input("Enter username: ")
                    new_password = input("Enter new password: ")
                    
                    result = grade_system.change_user_password(username, new_password)
                    print(result)
                except Exception as e:
                    print(f"Error: {e}")
            
            # Login user authentication
            elif choice == "3":
                username = input("Enter username: ")
                password = input("Enter password: ")
                
                success, role = grade_system.authenticate_user(username, password)
                if success:
                    print(f"Authentication successful! Role: {role}")
                else:
                    print("Authentication failed!")
            
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    # Using Display All Records Utility Functions. User can select which records to display.
    def display_menu():
        while True:
            print("\n--- DISPLAY ALL RECORDS ---")
            print("1. Display All Students")
            print("2. Display All Professors")
            print("3. Display All Courses")
            print("4. Display All Grades")
            print("0. Back to Main Menu")
            
            choice = input("Enter choice: ")
            
            if choice == "1":
                print(grade_system.display_all_students())
            
            elif choice == "2":
                print(grade_system.display_all_professors())
            
            elif choice == "3":
                print(grade_system.display_all_courses())
            
            elif choice == "4":
                try:
                    with open(grade_system.grades_file, 'r') as file:
                        reader = csv.reader(file)
                        header = next(reader)
                        print(f"\n{header[0]:<12} {header[1]:<12} {header[2]:<8}")
                        print("-" * 32)
                        for row in reader:
                            if row:
                                print(f"{row[0]:<12} {row[1]:<12} {row[2]:<8}")
                except FileNotFoundError:
                    print("No grades file found.")
            
            elif choice == "0":
                break
            
            else:
                print("Invalid choice!")
    
    
    print("Welcome to CheckMyGrade App!")
    
    # Initialize with some sample data if files are empty
    try:
        if not grade_system._read_all_students():
            print("Initializing with sample data...")
            # Sample Users
            grade_system.add_login_user("admin", "admin123", "admin")
            grade_system.add_login_user("student", "password", "student")
            
            # Sample courses
            grade_system.add_course("DATA240", "Introduction to Data Engineering", "3", "Basic of Data Engineering and Data Science")
            grade_system.add_course("DATA226", "Python For Data Science", "4", "Using Python for Data Science Applications")
            
            # Sample professors
            grade_system.add_professor("P001", "Dr. Smith", "smith@mycsu.edu", "Professor", "DATA240")
            grade_system.add_professor("P002", "Dr. Johnson", "johnson@mycsu.edu", "Adjunct Professor", "DATA226")

            # Sample Students - Each student gets unique ID
            grade_system.add_student("S001", "Alex", "Doe", "DATA240", "85", "B")
            grade_system.add_student("S002", "Austin", "Smith", "DATA240", "92", "A")
            grade_system.add_student("S003", "Alice", "Johnson", "DATA226", "78", "C")
            grade_system.add_student("S004", "John", "Wilson", "DATA226", "87", "B")
            grade_system.add_student("S005", "Emma", "Davis", "DATA240", "88", "B")
            
            # Sample Grades - Match student records exactly
            grade_system.add_grade("S001", "DATA240", "85")
            grade_system.add_grade("S002", "DATA240", "92")
            grade_system.add_grade("S003", "DATA226", "78")
            grade_system.add_grade("S004", "DATA226", "87")
            grade_system.add_grade("S005", "DATA240", "88")
            print("Sample data initialized!")
    except:
        pass
    
    while True:
        print_main_menu()
        choice = input("Enter your choice (0-7): ")
        
        if choice == "1":
            success, role = login_menu()
            if success:
                print(f"Logged in with role: {role}")
        
        elif choice == "2":
            student_menu()
        
        elif choice == "3":
            professor_menu()
        
        elif choice == "4":
            course_menu()
        
        elif choice == "5":
            grade_menu()
        
        elif choice == "6":
            user_menu()
        
        elif choice == "7":
            display_menu()
        
        elif choice == "0":
            print("Thank you for using CheckMyGrade App!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 0-7.")

# Run the main menu
if __name__ == "__main__":
    main_menu()