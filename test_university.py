import unittest
from university_system import University, Student, Course

class TestUniversitySystem(unittest.TestCase):
    def setUp(self):
        self.uni = University()

    def test_student_id_validation(self):
        # Valid ID
        Student("STU00001", "John Doe")
        # Invalid ID - too short
        with self.assertRaises(ValueError):
            Student("STU001", "Fail")
        # Invalid ID - wrong prefix
        with self.assertRaises(ValueError):
            Student("ABC00001", "Fail")

    def test_gpa_calculation(self):
        c1 = Course("CSE1010", 3)
        c2 = Course("MATH1010", 3)
        student = Student("STU00001", "John Doe")
        
        student.enroll(c1, 'A')  # 4.0 * 3 = 12
        student.enroll(c2, 'B')  # 3.0 * 3 = 9
        # Total points = 21, Total credits = 6, GPA = 3.5
        self.assertEqual(student.calculate_gpa(), 3.5)

    def test_update_grade(self):
        c1 = Course("CSE1010", 3)
        student = Student("STU00001", "John Doe")
        student.enroll(c1, 'B')
        self.assertEqual(student.calculate_gpa(), 3.0)
        
        student.update_grade(c1, 'A')
        self.assertEqual(student.calculate_gpa(), 4.0)

    def test_course_student_count(self):
        c1 = Course("CSE1010", 3)
        s1 = Student("STU00001", "Student 1")
        s2 = Student("STU00002", "Student 2")
        
        s1.enroll(c1, 'A')
        s2.enroll(c1, 'B')
        
        self.assertEqual(c1.get_student_count(), 2)
        self.assertIn(s1, c1.students)
        self.assertIn(s2, c1.students)

    def test_invalid_enrollment_grade(self):
        c1 = Course("CSE1010", 3)
        s1 = Student("STU00001", "Student 1")
        with self.assertRaises(ValueError):
            s1.enroll(c1, 'Z')

    def test_division_by_zero_gpa(self):
        s1 = Student("STU00001", "Student 1")
        self.assertEqual(s1.calculate_gpa(), 0.0)

if __name__ == '__main__':
    unittest.main()
