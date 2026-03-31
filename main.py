
import json
import os
import csv

FILE = "students"
CSV_FILE = "students.csv"

def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save(students):
    with open(FILE, "w") as f:
        json.dump(students, f, indent=2)

def export_csv(students):
    if not students:
        return
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        fields = ["id", "name", "age", "course", "status"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)

def create_student(students):
    print("\n-- Register Student --")

    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Age: "))
        if age <= 0 or age > 120:
            raise ValueError
    except ValueError:
        print("Invalid age.")
        return

    course = input("Course or program: ").strip()
    if not course:
        print("Course cannot be empty.")
        return

    new_id = max((s["id"] for s in students), default=0) + 1

    student = {
        "id": new_id,
        "name": name,
        "age": age,
        "course": course,
        "status": "active"
    }

    students.append(student)
    save(students)
    export_csv(students)
    print(f"Student registered with ID {new_id}.")

def list_students(students):
    print("\n-- Student List --")
    if not students:
        print("No students registered.")
        return
    print(f"\n{'ID':<5} {'Name':<20} {'Age':<5} {'Course':<20} {'Status'}")
    print("-" * 60)
    for s in students:
        print(f"{s['id']:<5} {s['name']:<20} {s['age']:<5} {s['course']:<20} {s['status']}")
    export_csv(students)

def search_student(students):
    print("\n-- Search Student --")
    term = input("Enter ID or name: ").strip()

    if term.isdigit():
        results = [s for s in students if s["id"] == int(term)]
    else:
        results = [s for s in students if term.lower() in s["name"].lower()]

    if not results:
        print("No results found.")
        return

    for s in results:
        print(f"\nID: {s['id']}")
        print(f"Name: {s['name']}")
        print(f"Age: {s['age']}")
        print(f"Course: {s['course']}")
        print(f"Status: {s['status']}")

def update_student(students):
    print("\n-- Update Student --")
    try:
        search_id = int(input("Student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = next((s for s in students if s["id"] == search_id), None)
    if not student:
        print(f"No student found with ID {search_id}.")
        return

    print(f"Editing {student['name']} (press Enter to keep current value)")

    name = input(f"Name [{student['name']}]: ").strip()
    if name:
        student["name"] = name

    age = input(f"Age [{student['age']}]: ").strip()
    if age:
        try:
            student["age"] = int(age)
        except ValueError:
            print("Invalid age, keeping current value.")

    course = input(f"Course [{student['course']}]: ").strip()
    if course:
        student["course"] = course

    change = input(f"Current status: {student['status']} -- Change? (y/n): ").strip().lower()
    if change == "y":
        student["status"] = "inactive" if student["status"] == "active" else "active"

    save(students)
    export_csv(students)
    print("Student updated.")

def delete_student(students):
    print("\n-- Delete Student --")
    try:
        delete_id = int(input("Student ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = next((s for s in students if s["id"] == delete_id), None)
    if not student:
        print(f"No student found with ID {delete_id}.")
        return

    confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        save(students)
        export_csv(students)
        print("Student deleted.")
    else:
        print("Cancelled.")

def menu():
    print("\n===============================")
    print(" Student Management System")
    print("===============================")
    print("1. Register student")
    print("2. List students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")
    print("===============================")

def main():
    students = load()
    running = True
    while running:
        menu()
        option = input("Select an option: ").strip()
        if option == "1":
            create_student(students)
        elif option == "2":
            list_students(students)
        elif option == "3":
            search_student(students)
        elif option == "4":
            update_student(students)
        elif option == "5":
            delete_student(students)
        elif option == "6":
            print("Goodbye!")
            running = False
        else:
            print("Invalid option.")
        if running:
            input("\nPress Enter to continue...")

main()