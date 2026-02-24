import csv

class Course:
    """
    Represents a university course.
    Designed and Implemented by: Zhiwei Liang
    """
    def __init__(self, course_code, credits):
        self.course_code = course_code
        self.credits = credits
        self.students = []

    def add_student(self, student):
        """Adds a Student object to the course's student list."""
        if student not in self.students:
            self.students.append(student)

    def get_student_count(self):
        """Returns the number of students enrolled."""
        return len(self.students)

    def __repr__(self):
        return f"Course({self.course_code}, {self.credits} credits)"


class Student:
    """
    Represents a university student.
    Designed and Implemented by: Zhiwei Liang
    """
    GRADE_POINTS = {
        'A': 4.0, 'A-': 3.7, 'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7, 'D+': 1.3, 'D': 1.0, 'F': 0.0
    }

    def __init__(self, student_id, name):
        """
        Initializes a student with a student ID and name.
        Validation: Starts with 'STU' and is 8 characters long.
        """
        if not (isinstance(student_id, str) and student_id.startswith('STU') and len(student_id) == 8):
            raise ValueError(f"Invalid Student ID: {student_id}. Must be 8 characters long and start with 'STU'.")
        
        self.student_id = student_id
        self.name = name
        self.courses = {}  # Dictionary mapping Course objects to letter grades

    def enroll(self, course, grade):
        """Enrolls the student in a course with an initial grade."""
        if grade not in self.GRADE_POINTS:
            raise ValueError(f"Invalid grade: {grade}")
        self.courses[course] = grade
        course.add_student(self)

    def update_grade(self, course, grade):
        """Updates the grade for an existing course."""
        if course not in self.courses:
            raise ValueError(f"Student not enrolled in course: {course.course_code}")
        if grade not in self.GRADE_POINTS:
            raise ValueError(f"Invalid grade: {grade}")
        self.courses[course] = grade

    def calculate_gpa(self):
        """
        Calculates the GPA based on 4.0 scale.
        Formula: Sum(grade_points * credits) / Sum(credits)
        """
        total_points = 0.0
        total_credits = 0
        
        for course, grade in self.courses.items():
            points = self.GRADE_POINTS.get(grade, 0.0)
            total_points += points * course.credits
            total_credits += course.credits
            
        if total_credits == 0:
            return 0.0
        
        return round(total_points / total_credits, 2)

    def get_courses(self):
        """Returns a list of course codes the student is enrolled in."""
        return [course.course_code for course in self.courses]

    def get_course_info(self):
        """Returns a list of tuples (course_code, grade)."""
        return [(course.course_code, grade) for course, grade in self.courses.items()]

    def __repr__(self):
        return f"Student({self.student_id}, {self.name})"


class University:
    """
    Manages students and courses.
    Designed and Implemented by: Shim, Ryan
    """
    def __init__(self):
        self.students = {}  # student_id -> Student object
        self.courses = {}   # course_code -> Course object

    def add_course(self, course_code, credits):
        """Adds a new course to the university."""
        if course_code not in self.courses:
            self.courses[course_code] = Course(course_code, int(credits))
        return self.courses[course_code]

    def add_student(self, student_id, name):
        """Adds a new student to the university."""
        if student_id not in self.students:
            self.students[student_id] = Student(student_id, name)
        return self.students[student_id]

    def load_data(self, student_csv_path, course_csv_path):
        """Loads courses and students from CSV files."""
        # 1. Load Courses
        with open(course_csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.add_course(row['course_code'], row['credits'])

        # 2. Load Students and Enrollments
        with open(student_csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                student_id = row['student_id']
                name = row['name']
                student = self.add_student(student_id, name)
                
                # Parse courses field: e.g., "MATH2010:C+;PSYCH1010:B+"
                enrollments = row['courses'].strip()
                if enrollments:
                    for entry in enrollments.split(';'):
                        if ':' in entry:
                            course_code, grade = entry.split(':')
                            if course_code in self.courses:
                                student.enroll(self.courses[course_code], grade)

    def get_student_gpa(self, student_id):
        """Returns the GPA of a student."""
        if student_id in self.students:
            return self.students[student_id].calculate_gpa()
        return None

    def get_top_students(self, n):
        """Returns the top n students by GPA."""
        sorted_students = sorted(
            self.students.values(),
            key=lambda s: s.calculate_gpa(),
            reverse=True
        )
        return sorted_students[:n]
