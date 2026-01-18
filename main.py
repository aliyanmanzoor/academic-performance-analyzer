from student import Students 
from database import DatabaseHandler
from analytics import PerformaneAnalytics
from utils import validate_marks, print_header

def main():
    db = DatabaseHandler()
    analytics = PerformaneAnalytics()

    raw_data = db.load_data()
    students = []
    for item in raw_data:
        s = Students(item['id'], item['name'], item['courses'])
        students.append(s)

    while True:
        print_header("ACADEMIC ANALYZER")
        print("1. Add Student\n2. View All Student & GPA\n3. View Rankings\n4. Save & Exit")
        choice = input("Select an option: ")

        if choice == '1':
            s_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            new_student = Students(s_id, name)

            while True:
                c_name = input("Enter Course Name (or 'done' to finish): ")
                if c_name.lower() == 'done': break
                marks = validate_marks(f"Enter marks for {c_name}: ")
                new_student.add_course(c_name, marks)

            students.append(new_student)
            print("Student added successfully!")

        elif choice == '2':
            print_header("STUDENT RECORDS")
            for s in students:
                print(f"ID: {s.student_id} | Name: {s.name} | GPA: {s.calculate_gpa()}")

        elif choice == '3':
            print_header("TOP PERFORMERS")
            ranked = analytics.get_rankings(students)
            for i, s in enumerate(ranked, 1):
                print(f"{i}. {s.name} (GPA: {s.calculate_gpa()})")
            print(f"\nClass Average GPA: {analytics.get_class_average(students)}")

        elif choice == '4':
            db.save_data(students)
            print("Data saved!!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()