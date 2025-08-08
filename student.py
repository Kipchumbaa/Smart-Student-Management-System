import json
import csv
import os
from google.colab import files

# data files
JSON_FILE = "students.json"
CSV_FILE = "students.csv"

# a sample data for students
sample_students = [
    {"id": 1, "name": "Alice Johnson", "age": 20, "grade": "A"},
    {"id": 2, "name": "Bob Smith", "age": 22, "grade": "B"},
    {"id": 3, "name": "Carol White", "age": 19, "grade": "A-"}
]

# upload the data
def load_students():
    created = False
    if not os.path.exists(JSON_FILE):
        print("[INFO] 'students.json' not found. Creating with sample data...")
        save_students(sample_students)
        created = True
    if not os.path.exists(CSV_FILE):
        print("[INFO] 'students.csv' not found. Creating with sample data...")
        export_to_csv(sample_students)
        created = True
    if created:
        print("[INFO] You can download 'students.csv', edit it in Excel, and upload back later.")
    with open(JSON_FILE, "r") as f:
        return json.load(f)

# save your data
def save_students(students):
    with open(JSON_FILE, "w") as f:
        json.dump(students, f, indent=4)

# export your data to CSV files
def export_to_csv(students):
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "age", "grade"])
        writer.writeheader()
        writer.writerows(students)

# A download for your CSV files in collab
def download_csv():
    if os.path.exists(CSV_FILE):
        files.download(CSV_FILE)
    else:
        print("[ERROR] CSV file not found. Try exporting first.")

# CSV upload to import from Excel
def import_from_excel(students):
    print("Please upload your updated 'students.csv' file from Excel...")
    uploaded = files.upload()
    if CSV_FILE in uploaded:
        with open(CSV_FILE, "r") as f:
            reader = csv.DictReader(f)
            new_data = list(reader)

        # Converts ages and ids to integers
        for s in new_data:
            s["id"] = int(s["id"])
            s["age"] = int(s["age"])

        updated_count = 0
        added_count = 0
        existing_ids = [s["id"] for s in students]

        for s in new_data:
            if s["id"] in existing_ids:
                
                for stu in students: # upfdates the existing record
                    if stu["id"] == s["id"]:
                        stu.update(s)
                        updated_count += 1
                        break
            else:
                
                students.append(s) # adds new record
                added_count += 1

        save_students(students)
        export_to_csv(students)
        print(f"[MERGE] {updated_count} existing student(s) updated, {added_count} new student(s) added from Excel.")
    else:
        print("[ERROR] No 'students.csv' file uploaded.")

# function :
# 1. Adds a student
def add_student(students):
    new_id = max([s["id"] for s in students], default=0) + 1
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    grade = input("Enter grade: ")
    students.append({"id": new_id, "name": name, "age": age, "grade": grade})
    save_students(students)
    export_to_csv(students)
    print("[INFO] Student added successfully.")

# 2. View student
def view_students(students):
    if not students:
        print("[INFO] No student records found.")
    else:
        print("\n--- Student List ---")
        for s in students:
            print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']}")

# ---------- Delete Student ----------
def delete_student(students):
    student_id = int(input("Enter student ID to delete: "))
    updated_students = [s for s in students if s["id"] != student_id]
    if len(updated_students) != len(students):
        save_students(updated_students)
        export_to_csv(updated_students)
        print("[INFO] Student deleted successfully.")
        return updated_students
    else:
        print("[INFO] Student not found.")
        return students

# 3. Update an existing student
def update_student(students):
    student_id = int(input("Enter student ID to update: "))
    for s in students:
        if s["id"] == student_id:
            s["name"] = input(f"Enter new name ({s['name']}): ") or s["name"]
            s["age"] = int(input(f"Enter new age ({s['age']}): ") or s["age"])
            s["grade"] = input(f"Enter new grade ({s['grade']}): ") or s["grade"]
            save_students(students)
            export_to_csv(students)
            print("[INFO] Student updated successfully.")
            return
    print("[INFO] Student not found.")

# 4. Student menu
def menu():
    students = load_students()

    while True:
        print("\nStudent Management System")
        print("-----------------------------------")
        print("1. View all students")
        print("2. Add student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Search student")
        print("6. Import from Excel")
        print("7. Download CSV")
        print("8. Save & Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            students = delete_student(students)
        elif choice == "5":
            keyword = input("Enter search keyword: ").lower()
            results = [s for s in students if keyword in s["name"].lower()]
            if results:
                for s in results:
                    print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']}")
            else:
                print("[INFO] No matching students found.")
        elif choice == "6":
            import_from_excel(students)
        elif choice == "7":
            download_csv()
        elif choice == "8":
            save_students(students)
            export_to_csv(students)
            print("[INFO] All changes saved to 'students.json' and 'students.csv'. Goodbye!")
            break
        else:
            print("[ERROR] Invalid choice. Try again.")

# Run menu
menu()
