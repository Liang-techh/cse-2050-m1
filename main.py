from university_system import University

def main():
    # Initialize University
    uni = University()
    
    # Load Data
    student_csv = 'university_data.csv'
    course_csv = 'course_catalog.csv'
    
    print(f"--- Loading data from {student_csv} and {course_csv} ---")
    try:
        uni.load_data(student_csv, course_csv)
        print("Data loaded successfully.")
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # 1. Total number of students and courses
    print(f"\nTotal Students: {len(uni.students)}")
    print(f"Total Courses: {len(uni.courses)}")

    # 2. Top 5 performing students
    print("\n--- Top 5 Performing Students ---")
    top_students = uni.get_top_students(5)
    for i, s in enumerate(top_students, 1):
        print(f"{i}. {s.name} ({s.student_id}) - GPA: {s.calculate_gpa()}")

    # 3. List students in a specific course (e.g., CSE2050)
    target_course = "CSE2050"
    if target_course in uni.courses:
        course_obj = uni.courses[target_course]
        print(f"\n--- Students enrolled in {target_course} ({course_obj.get_student_count()} total) ---")
        # List first 10 students for brevity
        for s in course_obj.students[:10]:
            grade = s.courses[course_obj]
            print(f"- {s.name} ({s.student_id}): Grade {grade}")
        if len(course_obj.students) > 10:
            print("...")

    # 4. Check a specific student's GPA
    test_id = "STU00001"
    if test_id in uni.students:
        s = uni.students[test_id]
        print(f"\n--- GPA of {s.name} ({test_id}) ---")
        print(f"GPA: {s.calculate_gpa()}")
        print("Enrolled Courses:")
        for code, grade in s.get_course_info():
            print(f"  - {code}: {grade}")

if __name__ == "__main__":
    main()
