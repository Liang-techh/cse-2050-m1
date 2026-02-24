# University System - Milestone 1

This project implements a university management system that represents students and courses as objects, handles GPA calculations, and loads data from CSV files.

## Project Structure

- `university_system.py`: Contains the core `Course`, `Student`, and `University` classes.
- `main.py`: A demonstration script that loads data and performs queries.
- `test_university.py`: Unit tests for the system.
- `university_data.csv`: Student data (student ID, name, enrollments).
- `course_catalog.csv`: Course data (course code, credits).

## Requirements

- Python 3.x

## How to Run

### Run the Demonstration Script
To see the system in action (loading data, showing top students, and listing course enrollments), run:
```bash
python main.py
```

### Run the Unit Tests
To verify the functionality of the core classes, run:
```bash
python test_university.py
```

## Implementation Details

- **Student ID Validation**: Student IDs are validated to be 8 characters long and start with 'STU'.
- **GPA Calculation**: GPA is calculated on a 4.0 scale using the formula $\sum (\text{grade\_points} \times \text{credits}) / \sum \text{credits}$.
- **Data Loading**: The system uses the standard `csv` module to parse the provided data files and construct the object graph.
