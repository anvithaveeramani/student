class Student:
    c_id= 1

    def __init__(self, name, age):
        self.stu_id = f"S{Student.c_id:04d}"
        Student.c_id+= 1
        self.name = name
        self.age = age
        self.ass_cou = []

    def assign_course(self, course):
        self.ass_cou.append(course)

    def display_info(self):
        print(" Student Details ")
        print(f"Student ID: {self.stu_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print("Courses :")
        if not self.ass_cou:
            print("Empty")
        else:
            for i in self.ass_cou:
                print(f"{i.cou_name} ({i.cou_id})")
class Course:
    c_id = 1

    def __init__(self, cou_name, instructor):
        self.cou_id = f"C{Course.c_id:04d}"
        Course.c_id += 1
        self.cou_name = cou_name
        self.instructor = instructor

    def display_course(self):
        print(f"{self.cou_id:10}{self.cou_name:15}{self.instructor}")
students_list = []
courses_list = []

def add_student():
    try:
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
    except:
        print("INVALID Age must be a number.")
        return 
        
    stu= Student(name,age)
    students_list.append(stu)
    print(f"Student Id:{stu.stu_id}")

def add_course():
    cou_name = input("Enter course name: ")
    instructor = input("Enter instructor name: ")

    c= Course(cou_name, instructor)
    courses_list.append(c)
    print(f"Course ID = {c.cou_id}")

def assign_coustu():
    stu_id = input("Enter Student ID: ")
    cou_id = input("Enter Course ID: ")

    s= next((i for i in students_list if i.stu_id == stu_id), None)
    c = next((i for i in courses_list if i.cou_id == cou_id), None)

    if not s:
        print("Error: Invalid Student ID.")
        return

    if not c:
        print("Error: Invalid Course ID.")
        return

    s.assign_course(c)
    print(f"Course {c.cou_name}' assigned to {s.name}")

def view_details():
    student_id = input("Enter Student ID: ")

    student = next((s for s in students_list if s.stu_id == student_id), None)

    if not student:
        print("Error: Student not found.")
        return

    student.display_info()

def stu_list():
     for s in students_list:
            print(f"{s.stu_id} | {s.name:10} | {s.age}")

def cou_list():
    print("\n--- All Courses ---")
    print(f"{'Course ID':10} {'Course Name':15} Instructor")
    print("-" * 50)

    for c in courses_list:
        print(c.display_course())


while True:
    print("=====Student Course Management System =====")
    print("1. Add New Student")
    print("2. Add New Course")
    print("3. Assign Course to Student")
    print("4. View Student Details")
    print("5. List All Students")
    print("6. List All Courses")
    print("7. Exit")
    print("="*15)

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_course()
    elif choice == "3":
        assign_coustu()
    elif choice == "4":
        view_details()
    elif choice == "5":
        stu_list()
    elif choice == "6":
        cou_list()
    elif choice == "7":
        print("Exiting program... Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")

