from student import Student
from storage import load_data, save_data
from analytics import class_average, topper, weak_students
from display import display_student


def main():
    students = load_data()

    while True:
        print("\n===== SAPAS MENU =====")
        print("1. Add Student")
        print("2. Add Marks")
        print("3. Add Attendance")
        print("4. Add Remark")
        print("5. View Students")
        print("6. Analytics")
        print("7. Save & Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            sid = input("ID: ")
            name = input("Name: ")
            gender = input("Gender: ")
            cls = input("Class: ")
            students.append(Student(sid, name, gender, cls))
            print("Student added!")

        elif ch == "2":
            sid = input("Enter ID: ")
            for s in students:
                if s.sid == sid:
                    sub = input("Subject: ")
                    marks = input("Marks: ")
                    try:
                        s.add_marks(sub, marks)
                        print("Marks added")
                    except Exception as e:
                        print(e)

        elif ch == "3":
            sid = input("Enter ID: ")
            for s in students:
                if s.sid == sid:
                    att = input("Attendance %: ")
                    try:
                        s.set_attendance(att)
                        print("Attendance updated")
                    except Exception as e:
                        print(e)

        elif ch == "4":
            sid = input("Enter ID: ")
            for s in students:
                if s.sid == sid:
                    r = input("Enter remark: ")
                    s.add_remark(r)

        elif ch == "5":
            for s in students:
                display_student(s)

        elif ch == "6":
            print("\nClass Average:", round(class_average(students), 2))

            t = topper(students)
            if t:
                print("Topper:", t.name, "-", round(t.average(), 2))

            weak = weak_students(students)
            print("Weak Students:", [s.name for s in weak])

        elif ch == "7":
            save_data(students)
            print("Data saved. Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()