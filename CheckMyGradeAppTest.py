import unittest
import csv
import os
import tempfile
import shutil
from unittest.mock import patch, mock_open
import hashlib
from CheckMyGradeApp import (Professor, Course, Student, LoginUser, Grades, CheckMyGrade)

# Testing Professor
class TestProfessor(unittest.TestCase):
    
    def setUp(self):
        """Set up test data for Professor tests"""
        self.prof = Professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
    
    def test_professor_initialization(self):
        """Test Professor object initialization"""
        self.assertEqual(self.prof.prof_id, "P001")
        self.assertEqual(self.prof.prof_name, "Dr. Smith")
        self.assertEqual(self.prof.prof_email, "smith@edu.com")
        self.assertEqual(self.prof.prof_rank, "Professor")
        self.assertEqual(self.prof.prof_course_id, "CS101")
    
    def test_display_professor(self):
        """Test professor display functionality"""
        expected = "Professor ID: P001, Name: Dr. Smith, Email: smith@edu.com, Rank: Professor, Course ID: CS101"
        self.assertEqual(self.prof.display_professor(), expected)
    
    def test_show_course_details_by_professor(self):
        """Test showing course details by professor"""
        expected = "Professor Dr. Smith teaches Course ID: CS101"
        self.assertEqual(self.prof.show_course_details_by_professor(), expected)

        expected = "Professor Dr. Smith teaches Course ID: CS101"
        self.assertEqual(self.prof.show_course_details_by_professor(), expected)


class TestCourse(unittest.TestCase):
    """Test cases for Course class"""
    
    def setUp(self):
        """Set up test data for Course tests"""
        self.course = Course("CS101", "Intro to Programming", "3", "Basic programming concepts")
    
    def test_course_initialization(self):
        """Test Course object initialization"""
        self.assertEqual(self.course.course_id, "CS101")
        self.assertEqual(self.course.course_name, "Intro to Programming")
        self.assertEqual(self.course.course_credits, "3")
        self.assertEqual(self.course.course_description, "Basic programming concepts")
    
    def test_display_course(self):
        """Test course display functionality"""
        expected = "Course ID: CS101, Name: Intro to Programming, Credits: 3, Description: Basic programming concepts"
        self.assertEqual(self.course.display_course(), expected)
    
    def test_add_new_course(self):
        """Test adding new course - updates object attributes only"""
        # Note: This method only updates the object in memory, no persistence
        self.course.add_new_course("MATH201", "Calculus II", "4", "Advanced calculus")
        self.assertEqual(self.course.course_id, "MATH201")
        self.assertEqual(self.course.course_name, "Calculus II")
        self.assertEqual(self.course.course_credits, "4")
        self.assertEqual(self.course.course_description, "Advanced calculus")


class TestStudent(unittest.TestCase):
    """Test cases for Student class"""
    
    def setUp(self):
        """Set up test data for Student tests"""
        self.student = Student("S001", "John", "Doe", "CS101", "85", "B")
    
    def test_student_initialization(self):
        """Test Student object initialization"""
        self.assertEqual(self.student.student_id, "S001")
        self.assertEqual(self.student.student_first_name, "John")
        self.assertEqual(self.student.student_last_name, "Doe")
        self.assertEqual(self.student.student_course_id, "CS101")
        self.assertEqual(self.student.student_marks, "85")
        self.assertEqual(self.student.student_grades, "B")
    
    def test_display_student_records(self):
        """Test student records display"""
        expected = "Student ID: S001, Name: John Doe, Course ID: CS101, Marks: 85, Grades: B"
        self.assertEqual(self.student.display_student_records(), expected)

    
    def test_check_student_grades(self):
        """Test checking student grades"""
        self.assertEqual(self.student.check_student_grades(), "B")
    
    def test_check_student_marks(self):
        """Test checking student marks"""
        self.assertEqual(self.student.check_student_marks(), "85")


class TestLoginUser(unittest.TestCase):
    """Test cases for LoginUser class"""
    
    def setUp(self):
        """Set up test data for LoginUser tests"""
        self.user = LoginUser("admin", "password123", "admin")
    
    def test_login_user_initialization(self):
        """Test LoginUser object initialization"""
        self.assertEqual(self.user.username, "admin")
        self.assertEqual(self.user.password, "password123")
        self.assertEqual(self.user.role, "admin")
    
    def test_login_success(self):
        """Test successful login"""
        self.assertTrue(self.user.login("admin", "password123"))
    
    def test_login_failure(self):
        """Test failed login with wrong credentials"""
        self.assertFalse(self.user.login("admin", "wrongpassword"))
        self.assertFalse(self.user.login("wronguser", "password123"))
    
    def test_logout(self):
        """Test logout functionality"""
        expected = "User logged out successfully"
        self.assertEqual(self.user.logout(), expected)
    
    def test_change_password(self):
        """Test password change"""
        result = self.user.change_password("newpassword")
        self.assertEqual(result, "Password changed successfully")
        self.assertEqual(self.user.password, "newpassword")
        self.assertTrue(self.user.login("admin", "newpassword"))
    
    def test_encrypt_password(self):
        """Test password encryption"""
        encrypted = LoginUser.encrypt_password("password123")
        expected_hash = hashlib.sha256("password123".encode()).hexdigest()
        self.assertEqual(encrypted, expected_hash)
    
    def test_decrypt_password(self):
        """Test password decryption (should return message about impossibility)"""
        result = self.user.decrypt_password("somehash")
        self.assertEqual(result, "Decryption not possible with SHA-256")


class TestGrades(unittest.TestCase):
    """Test cases for Grades class"""
    
    def setUp(self):
        """Set up test data for Grades tests"""
        self.grade = Grades("S001", "CS101", "85")
    
    def test_grades_initialization(self):
        """Test Grades object initialization"""
        self.assertEqual(self.grade.student_id, "S001")
        self.assertEqual(self.grade.course_id, "CS101")
        self.assertEqual(self.grade.grade, "85")
    
    def test_display_grades(self):
        """Test grades display"""
        expected = "Student ID: S001, Course ID: CS101, Grade: 85"
        self.assertEqual(self.grade.display_grades(), expected)
    
    def test_add_grade(self):
        """Test adding grade"""
        self.grade.add_grade("S002", "MATH201", "92")
        self.assertEqual(self.grade.student_id, "S002")
        self.assertEqual(self.grade.course_id, "MATH201")
        self.assertEqual(self.grade.grade, "92")
    
    def test_modify_grade(self):
        """Test modifying grade"""
        # Test partial modification
        self.grade.modify_grade(grade="90")
        self.assertEqual(self.grade.grade, "90")
        self.assertEqual(self.grade.student_id, "S001")  # Should remain unchanged
        
        # Test multiple field modification
        self.grade.modify_grade(student_id="S003", course_id="PHYS101")
        self.assertEqual(self.grade.student_id, "S003")
        self.assertEqual(self.grade.course_id, "PHYS101")


class TestCheckMyGrade(unittest.TestCase):
    """Test cases for CheckMyGrade system class"""
    
    def setUp(self):
        """Set up test environment with temporary directory"""
        # Create a temporary directory for test files
        self.test_dir = tempfile.mkdtemp()
        self.original_cwd = os.getcwd()
        os.chdir(self.test_dir)
        
        # Initialize CheckMyGrade system
        self.system = CheckMyGrade()
    
    def tearDown(self):
        """Clean up test environment"""
        os.chdir(self.original_cwd)
        shutil.rmtree(self.test_dir)
    
    def test_initialization(self):
        """Test CheckMyGrade system initialization"""
        # Check if CSV files are created with headers
        self.assertTrue(os.path.exists(self.system.students_file))
        self.assertTrue(os.path.exists(self.system.professors_file))
        self.assertTrue(os.path.exists(self.system.courses_file))
        self.assertTrue(os.path.exists(self.system.login_file))
        self.assertTrue(os.path.exists(self.system.grades_file))
    

    
    # STUDENT MANAGEMENT TESTS
    def test_add_student_success(self):
        """Test successful student addition"""
        student = self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.assertIsInstance(student, Student)
        self.assertEqual(student.student_id, "S001")
        
        # Verify student is saved to file
        students = self.system._read_all_students()
        self.assertEqual(len(students), 1)
        self.assertEqual(students[0][0], "S001")
    
    def test_add_student_empty_id(self):
        """Test adding student with empty ID"""
        with self.assertRaises(ValueError) as context:
            self.system.add_student("", "John", "Doe", "CS101", "85", "B")
        self.assertIn("Student ID cannot be null or empty", str(context.exception))
    
    def test_add_student_duplicate_id(self):
        """Test adding student with duplicate ID"""
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        
        with self.assertRaises(ValueError) as context:
            self.system.add_student("S001", "Jane", "Smith", "CS102", "90", "A")
        self.assertIn("Student ID S001 already exists", str(context.exception))
    
    def test_delete_student_success(self):
        """Test successful student deletion"""
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        result = self.system.delete_student("S001")
        
        self.assertEqual(result, "Student S001 deleted successfully")
        students = self.system._read_all_students()
        self.assertEqual(len(students), 0)
    
    def test_delete_student_not_found(self):
        """Test deleting non-existent student"""
        with self.assertRaises(ValueError) as context:
            self.system.delete_student("S999")
        self.assertIn("Student with ID S999 not found", str(context.exception))
    
    def test_modify_student_success(self):
        """Test successful student modification"""
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        result = self.system.modify_student("S001", first_name="Jane", marks="90")
        
        self.assertEqual(result, "Student S001 modified successfully")
        students = self.system._read_all_students()
        self.assertEqual(students[0][1], "Jane")  # first_name
        self.assertEqual(students[0][4], "90")    # marks
        self.assertEqual(students[0][2], "Doe")   # last_name should remain unchanged
    
    def test_modify_student_not_found(self):
        """Test modifying non-existent student"""
        with self.assertRaises(ValueError) as context:
            self.system.modify_student("S999", first_name="Jane")
        self.assertIn("Student with ID S999 not found", str(context.exception))
    
    def test_search_students(self):
        """Test student search functionality - searches by student_id only"""
        # Add test students
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.system.add_student("S002", "Jane", "Smith", "CS101", "92", "A")
        self.system.add_student("S003", "Bob", "Johnson", "MATH201", "78", "C")
        
        # Search by partial student ID
        results = self.system.search_students("S00")
        self.assertEqual(len(results), 3)  # All students have S00 in ID
        
        # Search by specific student ID
        results = self.system.search_students("S001")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0], "S001")
        
        # Search for non-existent ID
        results = self.system.search_students("S999")
        self.assertEqual(len(results), 0)
    
    def test_sort_students(self):
        """Test student sorting functionality - sorts by student_id only"""
        # Add test students
        self.system.add_student("S003", "Alice", "Brown", "CS101", "95", "A")
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.system.add_student("S002", "Jane", "Smith", "MATH201", "92", "A")
        
        # Sort by student ID (ascending - default)
        sorted_students = self.system.sort_students()
        self.assertEqual(sorted_students[0][0], "S001")
        self.assertEqual(sorted_students[1][0], "S002") 
        self.assertEqual(sorted_students[2][0], "S003")
        
        # Sort by student ID (descending)
        sorted_students = self.system.sort_students(reverse=True)
        self.assertEqual(sorted_students[0][0], "S003")
        self.assertEqual(sorted_students[1][0], "S002")
        self.assertEqual(sorted_students[2][0], "S001")
    
    # PROFESSOR MANAGEMENT TESTS
    def test_add_professor_success(self):
        """Test successful professor addition"""
        professor = self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        self.assertIsInstance(professor, Professor)
        self.assertEqual(professor.prof_id, "P001")
        
        # Verify professor is saved to file
        professors = self.system._read_all_professors()
        self.assertEqual(len(professors), 1)
        self.assertEqual(professors[0][0], "P001")
    
    def test_add_professor_empty_id(self):
        """Test adding professor with empty ID"""
        with self.assertRaises(ValueError) as context:
            self.system.add_professor("", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        self.assertIn("Professor ID cannot be null or empty", str(context.exception))
    
    def test_add_professor_duplicate_id(self):
        """Test adding professor with duplicate ID"""
        self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        
        with self.assertRaises(ValueError) as context:
            self.system.add_professor("P001", "Dr. Johnson", "johnson@edu.com", "Associate", "MATH201")
        self.assertIn("Professor ID P001 already exists", str(context.exception))
    
    def test_search_professors(self):
        """Test professor search functionality - searches by prof_id only"""
        # Add test professors
        self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        self.system.add_professor("P002", "Dr. Johnson", "johnson@edu.com", "Associate", "MATH201")
        self.system.add_professor("P003", "Dr. Wilson", "wilson@edu.com", "Assistant", "PHYS101")
        
        # Search by partial professor ID
        results = self.system.search_professors("P00")
        self.assertEqual(len(results), 3)  # All professors have P00 in ID
        
        # Search by specific professor ID
        results = self.system.search_professors("P001")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0], "P001")
        
        # Search for non-existent ID
        results = self.system.search_professors("P999")
        self.assertEqual(len(results), 0)
    
    def test_sort_professors(self):
        """Test professor sorting functionality - sorts by prof_id only"""
        # Add test professors
        self.system.add_professor("P003", "Dr. Wilson", "wilson@edu.com", "Assistant", "PHYS101")
        self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        self.system.add_professor("P002", "Dr. Johnson", "johnson@edu.com", "Associate", "MATH201")
        
        # Sort by professor ID (ascending - default)
        sorted_profs = self.system.sort_professors()
        self.assertEqual(sorted_profs[0][0], "P001")
        self.assertEqual(sorted_profs[1][0], "P002")
        self.assertEqual(sorted_profs[2][0], "P003")
        
        # Sort by professor ID (descending)
        sorted_profs = self.system.sort_professors(reverse=True)
        self.assertEqual(sorted_profs[0][0], "P003")
        self.assertEqual(sorted_profs[1][0], "P002")
        self.assertEqual(sorted_profs[2][0], "P001")
    
    # COURSE MANAGEMENT TESTS
    def test_add_course_success(self):
        """Test successful course addition"""
        course = self.system.add_course("CS101", "Intro to Programming", "3", "Basic programming")
        self.assertIsInstance(course, Course)
        self.assertEqual(course.course_id, "CS101")
        
        # Verify course is saved to file
        courses = self.system._read_all_courses()
        self.assertEqual(len(courses), 1)
        self.assertEqual(courses[0][0], "CS101")
    
    def test_add_course_empty_id(self):
        """Test adding course with empty ID"""
        with self.assertRaises(ValueError) as context:
            self.system.add_course("", "Intro to Programming", "3", "Basic programming")
        self.assertIn("Course ID cannot be null or empty", str(context.exception))
    
    def test_search_courses(self):
        """Test course search functionality - searches by course_id only"""
        # Add test courses
        self.system.add_course("CS101", "Intro to Programming", "3", "Basic programming")
        self.system.add_course("CS102", "Data Structures", "4", "Advanced programming")
        self.system.add_course("MATH201", "Calculus II", "4", "Advanced calculus")
        
        # Search by partial course ID
        results = self.system.search_courses("CS")
        self.assertEqual(len(results), 2)  # CS101 and CS102
        
        # Search by specific course ID
        results = self.system.search_courses("CS101")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][0], "CS101")
        
        # Search for non-existent ID
        results = self.system.search_courses("XYZ999")
        self.assertEqual(len(results), 0)
    
    def test_sort_courses(self):
        """Test course sorting functionality - sorts by course_id only"""
        # Add test courses
        self.system.add_course("MATH201", "Calculus II", "4", "Advanced calculus")
        self.system.add_course("CS101", "Intro to Programming", "3", "Basic programming")
        self.system.add_course("CS102", "Data Structures", "4", "Advanced programming")
        
        # Sort by course ID (ascending - default)
        sorted_courses = self.system.sort_courses()
        self.assertEqual(sorted_courses[0][0], "CS101")
        self.assertEqual(sorted_courses[1][0], "CS102")
        self.assertEqual(sorted_courses[2][0], "MATH201")
        
        # Sort by course ID (descending)
        sorted_courses = self.system.sort_courses(reverse=True)
        self.assertEqual(sorted_courses[0][0], "MATH201")
        self.assertEqual(sorted_courses[1][0], "CS102")
        self.assertEqual(sorted_courses[2][0], "CS101")
    
    # LOGIN MANAGEMENT TESTS
    def test_add_login_user_success(self):
        """Test successful login user addition"""
        result = self.system.add_login_user("admin", "password123", "admin")
        self.assertEqual(result, "User admin with role admin added successfully")
        
        # Verify user can authenticate
        success, role = self.system.authenticate_user("admin", "password123")
        self.assertTrue(success)
        self.assertEqual(role, "admin")
    
    def test_add_login_user_empty_username(self):
        """Test adding login user with empty username"""
        with self.assertRaises(ValueError) as context:
            self.system.add_login_user("", "password123")
        self.assertIn("Username cannot be null or empty", str(context.exception))
    
    def test_add_login_user_duplicate_username(self):
        """Test adding login user with duplicate username"""
        self.system.add_login_user("admin", "password123")
        
        with self.assertRaises(ValueError) as context:
            self.system.add_login_user("admin", "newpassword")
        self.assertIn("Username admin already exists", str(context.exception))
    
    def test_authenticate_user_success(self):
        """Test successful user authentication"""
        self.system.add_login_user("testuser", "testpass", "student")
        success, role = self.system.authenticate_user("testuser", "testpass")
        self.assertTrue(success)
        self.assertEqual(role, "student")
    
    def test_authenticate_user_failure(self):
        """Test failed user authentication"""
        self.system.add_login_user("testuser", "testpass", "student")
        success, role = self.system.authenticate_user("testuser", "wrongpass")
        self.assertFalse(success)
        self.assertIsNone(role)
        
        success, role = self.system.authenticate_user("wronguser", "testpass")
        self.assertFalse(success)
        self.assertIsNone(role)
    
    def test_change_user_password_success(self):
        """Test successful password change"""
        self.system.add_login_user("testuser", "oldpass", "student")
        result = self.system.change_user_password("testuser", "newpass")
        
        self.assertEqual(result, "Password changed for user testuser")
        
        # Test old password fails
        success, role = self.system.authenticate_user("testuser", "oldpass")
        self.assertFalse(success)
        
        # Test new password works and role is preserved
        success, role = self.system.authenticate_user("testuser", "newpass")
        self.assertTrue(success)
        self.assertEqual(role, "student")
    
    def test_change_user_password_not_found(self):
        """Test password change for non-existent user"""
        with self.assertRaises(ValueError) as context:
            self.system.change_user_password("nonexistent", "newpass")
        self.assertIn("User nonexistent not found", str(context.exception))
    
    # GRADES MANAGEMENT TESTS
    def test_add_grade_success(self):
        """Test successful grade addition"""
        result = self.system.add_grade("S001", "CS101", "85")
        expected = "Grade 85 added for student S001 in course CS101"
        self.assertEqual(result, expected)
        
        # Verify grade is saved
        grades = self.system.get_student_grades("S001")
        self.assertEqual(len(grades), 1)
        self.assertEqual(grades[0][2], "85")
    
    def test_get_student_grades(self):
        """Test getting student grades"""
        self.system.add_grade("S001", "CS101", "85")
        self.system.add_grade("S001", "MATH201", "92")
        self.system.add_grade("S002", "CS101", "78")
        
        grades = self.system.get_student_grades("S001")
        self.assertEqual(len(grades), 2)
        
        grades = self.system.get_student_grades("S002")
        self.assertEqual(len(grades), 1)
        
        grades = self.system.get_student_grades("S999")
        self.assertEqual(len(grades), 0)
    
    def test_get_course_grades(self):
        """Test getting course grades"""
        self.system.add_grade("S001", "CS101", "85")
        self.system.add_grade("S002", "CS101", "92")
        self.system.add_grade("S001", "MATH201", "78")
        
        grades = self.system.get_course_grades("CS101")
        self.assertEqual(len(grades), 2)
        
        grades = self.system.get_course_grades("MATH201")
        self.assertEqual(len(grades), 1)
    
    def test_calculate_student_average(self):
        """Test calculating student average"""
        self.system.add_grade("S001", "CS101", "85")
        self.system.add_grade("S001", "MATH201", "92")
        self.system.add_grade("S001", "PHYS101", "78")
        
        average = self.system.calculate_student_average("S001")
        expected_average = (85 + 92 + 78) / 3
        self.assertAlmostEqual(average, expected_average, places=2)
        
        # Test with no grades
        average = self.system.calculate_student_average("S999")
        self.assertEqual(average, 0)
    
    def test_calculate_course_statistics(self):
        """Test calculating course statistics"""
        self.system.add_grade("S001", "CS101", "85")
        self.system.add_grade("S002", "CS101", "92")
        self.system.add_grade("S003", "CS101", "78")
        
        stats = self.system.calculate_course_statistics("CS101")
        self.assertEqual(stats["count"], 3)
        self.assertAlmostEqual(stats["average"], (85 + 92 + 78) / 3, places=2)
        self.assertEqual(stats["min"], 78)
        self.assertEqual(stats["max"], 92)
        
        # Test with no grades
        stats = self.system.calculate_course_statistics("EMPTY_COURSE")
        self.assertEqual(stats["count"], 0)
        self.assertEqual(stats["average"], 0)
    
    # DISPLAY METHODS TESTS
    def test_display_all_students(self):
        """Test displaying all students using Student class display method"""
        # Test with no students
        result = self.system.display_all_students()
        self.assertEqual(result, "No students found")
        
        # Add students and test display
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.system.add_student("S002", "Jane", "Smith", "MATH201", "92", "A")
        
        result = self.system.display_all_students()
        self.assertIn("All Students:", result)
        # Verify it uses the Student class display format
        self.assertIn("Student ID: S001, Name: John Doe", result)
        self.assertIn("Student ID: S002, Name: Jane Smith", result)
        self.assertIn("Course ID: CS101", result)
        self.assertIn("Course ID: MATH201", result)
    
    def test_display_all_professors(self):
        """Test displaying all professors using Professor class display method"""
        # Test with no professors
        result = self.system.display_all_professors()
        self.assertEqual(result, "No professors found")
        
        # Add professors and test display
        self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        
        result = self.system.display_all_professors()
        self.assertIn("All Professors:", result)
        # Verify it uses the Professor class display format
        self.assertIn("Professor ID: P001, Name: Dr. Smith", result)
        self.assertIn("Email: smith@edu.com", result)
        self.assertIn("Rank: Professor", result)
    
    def test_display_all_courses(self):
        """Test displaying all courses using Course class display method"""
        # Test with no courses
        result = self.system.display_all_courses()
        self.assertEqual(result, "No courses found")
        
        # Add courses and test display
        self.system.add_course("CS101", "Intro to Programming", "3", "Basic programming")
        
        result = self.system.display_all_courses()
        self.assertIn("All Courses:", result)
        # Verify it uses the Course class display format
        self.assertIn("Course ID: CS101, Name: Intro to Programming", result)
        self.assertIn("Credits: 3", result)
        self.assertIn("Description: Basic programming", result)
    
    def test_is_unique_id(self):
        """Test unique ID validation"""
        # Test with empty files (should be unique)
        self.assertTrue(self.system._is_unique_id("student", "S001"))
        self.assertTrue(self.system._is_unique_id("professor", "P001"))
        self.assertTrue(self.system._is_unique_id("course", "CS101"))
        
        # Add entries and test uniqueness
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.assertFalse(self.system._is_unique_id("student", "S001"))
        self.assertTrue(self.system._is_unique_id("student", "S002"))
        
        # Test invalid entity type
        self.assertFalse(self.system._is_unique_id("invalid", "ID001"))
    
    def test_display_methods_use_class_methods(self):
        """Test that display_all methods use individual class display methods"""
        # Add test data
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.system.add_professor("P001", "Dr. Smith", "smith@edu.com", "Professor", "CS101")
        self.system.add_course("CS101", "Intro Programming", "3", "Basic programming")
        
        # Get display results
        student_display = self.system.display_all_students()
        prof_display = self.system.display_all_professors()
        course_display = self.system.display_all_courses()
        
        # Verify the format matches individual class display methods
        # Student display should match Student.display_student_records format
        self.assertIn("Student ID: S001, Name: John Doe, Course ID: CS101, Marks: 85, Grades: B", student_display)
        
        # Professor display should match Professor.display_professor format
        self.assertIn("Professor ID: P001, Name: Dr. Smith, Email: smith@edu.com, Rank: Professor, Course ID: CS101", prof_display)
        
        # Course display should match Course.display_course format
        self.assertIn("Course ID: CS101, Name: Intro Programming, Credits: 3, Description: Basic programming", course_display)


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete system"""
    
    def setUp(self):
        """Set up test environment"""
        self.test_dir = tempfile.mkdtemp()
        self.original_cwd = os.getcwd()
        os.chdir(self.test_dir)
        self.system = CheckMyGrade()
    
    def tearDown(self):
        """Clean up test environment"""
        os.chdir(self.original_cwd)
        shutil.rmtree(self.test_dir)
    
    def test_complete_workflow(self):
        """Test a complete workflow of the system"""
        # 1. Add courses
        self.system.add_course("CS101", "Intro to Programming", "3", "Basic programming concepts")
        self.system.add_course("MATH201", "Calculus II", "4", "Advanced calculus topics")
        
        # 2. Add professors
        self.system.add_professor("P001", "Dr. Smith", "smith@university.edu", "Professor", "CS101")
        self.system.add_professor("P002", "Dr. Johnson", "johnson@university.edu", "Associate Professor", "MATH201")
        
        # 3. Add students
        self.system.add_student("S001", "John", "Doe", "CS101", "85", "B")
        self.system.add_student("S002", "Jane", "Smith", "CS101", "92", "A")
        self.system.add_student("S003", "Bob", "Wilson", "MATH201", "78", "C")
        
        # 4. Add login users with roles
        self.system.add_login_user("admin", "admin123", "admin")
        self.system.add_login_user("student", "password", "student")
        
        # 5. Add grades
        self.system.add_grade("S001", "CS101", "85")
        self.system.add_grade("S002", "CS101", "92")
        self.system.add_grade("S003", "MATH201", "78")
        
        # 6. Test authentication with roles
        success, role = self.system.authenticate_user("admin", "admin123")
        self.assertTrue(success)
        self.assertEqual(role, "admin")
        
        success, role = self.system.authenticate_user("student", "password")
        self.assertTrue(success)
        self.assertEqual(role, "student")
        
        # 7. Test statistics
        cs101_stats = self.system.calculate_course_statistics("CS101")
        self.assertEqual(cs101_stats["count"], 2)
        self.assertAlmostEqual(cs101_stats["average"], 88.5, places=1)
        
        student_average = self.system.calculate_student_average("S001")
        self.assertEqual(student_average, 85)
        
        # 9. Test search functionality (by student ID only)
        s_students = self.system.search_students("S00")
        self.assertEqual(len(s_students), 3)  # All students have S00 in ID
        
        # 10. Test sorting (by student ID only)
        sorted_by_id = self.system.sort_students()
        self.assertEqual(sorted_by_id[0][0], "S001")  # First by ID
        self.assertEqual(sorted_by_id[1][0], "S002")  # Second by ID
        
        # 10. Verify all data persistence
        courses = self.system._read_all_courses()
        professors = self.system._read_all_professors()
        students = self.system._read_all_students()
        
        self.assertEqual(len(courses), 2)
        self.assertEqual(len(professors), 2)
        self.assertEqual(len(students), 3)


if __name__ == '__main__':
    # Create a test suite
    test_suite = unittest.TestLoader().loadTestsFromModule(__import__(__name__))
    
    # Run the tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print(f"{'='*50}")
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    if result.failures:
        print(f"\nFAILURES:")
        for test, traceback in result.failures:
            print(f"- {test}")
    
    if result.errors:
        print(f"\nERRORS:")
        for test, traceback in result.errors:
            print(f"- {test}")
