"""
Student Record Management System
Features: Add, View, Search, Update, Delete student records.
Storage: CSV or JSON (choose in the menu).
"""

import csv
import json
import os

CSV_FILE = "students.csv"
JSON_FILE = "students.json"
FIELDS = ["student_id", "name", "age", "course", "email"]


def load_records(storage):
    """Read student records from CSV or JSON."""
    filename = CSV_FILE if storage == "csv" else JSON_FILE

    if not os.path.exists(filename):
        return []

    try:
        if storage == "csv":
            with open(filename, "r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))

        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []

    except (OSError, json.JSONDecodeError, csv.Error) as error:
        print(f"Could not read data: {error}")
        return []


def save_records(records, storage):
    """Save all records to the selected file format."""
    filename = CSV_FILE if storage == "csv" else JSON_FILE

    try:
        if storage == "csv":
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(records)
        else:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(records, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Could not save data: {error}")
        return False


def get_text(prompt):
    """Get non-empty text from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def add_student(records):
    """Add a new student record."""
    student_id = get_text("Enter student ID: ")

    if any(student["student_id"].lower() == student_id.lower() for student in records):
        print("This student ID already exists.")
        return

    name = get_text("Enter name: ")
    while True:
        try:
            age = int(input("Enter age: "))
            if 1 <= age <= 100:
                break
            print("Age must be between 1 and 100.")
        except ValueError:
            print("Please enter age as a number.")

    course = get_text("Enter course: ")
    email = get_text("Enter email: ")

    records.append({
        "student_id": student_id,
        "name": name,
        "age": str(age),
        "course": course,
        "email": email
    })
    print("Student added successfully.")


def view_students(records):
    """Display all student records."""
    if not records:
        print("No student records found.")
        return

    print("\n" + "-" * 88)
    print(f"{'ID':<12} {'NAME':<22} {'AGE':<6} {'COURSE':<20} {'EMAIL':<25}")
    print("-" * 88)
    for student in records:
        print(
            f"{student['student_id']:<12} "
            f"{student['name'][:21]:<22} "
            f"{student['age']:<6} "
            f"{student['course'][:19]:<20} "
            f"{student['email'][:24]:<25}"
        )
    print("-" * 88)


def search_student(records):
    """Search by student ID or name."""
    keyword = get_text("Enter student ID or name to search: ").lower()
    matches = [
        student for student in records
        if keyword in student["student_id"].lower()
        or keyword in student["name"].lower()
    ]
    view_students(matches)


def update_student(records):
    """Update an existing student record."""
    student_id = get_text("Enter student ID to update: ").lower()

    for student in records:
        if student["student_id"].lower() == student_id:
            print("Press Enter to keep the current value.")
            for field in ["name", "age", "course", "email"]:
                new_value = input(f"{field.title()} [{student[field]}]: ").strip()
                if new_value:
                    if field == "age":
                        try:
                            age = int(new_value)
                            if not 1 <= age <= 100:
                                print("Invalid age. Keeping old value.")
                                continue
                        except ValueError:
                            print("Invalid age. Keeping old value.")
                            continue
                    student[field] = new_value
            print("Student updated successfully.")
            return

    print("Student ID not found.")


def delete_student(records):
    """Delete a record after confirmation."""
    student_id = get_text("Enter student ID to delete: ").lower()

    for index, student in enumerate(records):
        if student["student_id"].lower() == student_id:
            confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
            if confirm == "y":
                records.pop(index)
                print("Student deleted successfully.")
            else:
                print("Delete cancelled.")
            return

    print("Student ID not found.")


def choose_storage():
    """Choose CSV or JSON storage."""
    while True:
        choice = input("Choose storage format (1 = CSV, 2 = JSON): ").strip()
        if choice == "1":
            return "csv"
        if choice == "2":
            return "json"
        print("Please choose 1 or 2.")


def main():
    print("=" * 42)
    print(" STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 42)

    storage = choose_storage()
    records = load_records(storage)

    # Lambda and list comprehension examples used for simple summaries.
    print(f"Loaded {len([r for r in records])} student record(s).")
    records.sort(key=lambda student: student["name"].lower())

    while True:
        print("""
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Change Storage Format
7. Exit
""")
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student(records)
            save_records(records, storage)
        elif choice == "2":
            view_students(records)
        elif choice == "3":
            search_student(records)
        elif choice == "4":
            update_student(records)
            save_records(records, storage)
        elif choice == "5":
            delete_student(records)
            save_records(records, storage)
        elif choice == "6":
            # Save current records before switching formats.
            save_records(records, storage)
            new_storage = choose_storage()
            storage = new_storage
            records = load_records(storage)
            print(f"Switched to {storage.upper()} storage.")
        elif choice == "7":
            save_records(records, storage)
            print("Thank you for using Student Record Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
