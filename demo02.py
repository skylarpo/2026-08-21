students = []


def add_student(id, name):
    if check_student_exists(id):
        print(f"Student with ID {id} already exists.")
        return
    student = {'id': id, 
               'name': name,
               'course':[]}
    students.append(student)

def show_student():
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}", end= "")
        if len (student["course"]) > 0:
            print(", Courses: ", end="")
            for course in student["course"]:
                print(f"{course['name']} (Score: {course['score']})", end=", ")
            print()
        print()  # New line after each student

def check_student_exists(id):
    for student in students:
        if student["id"] == id:
            return True
    return False

def update_student_course(id):
    for student in students:
        if student["id"] == id:
            choice = input("1. Add Course\n2. Update Course Score\n3. Revoke Course\nEnter your choice: ")
            match choice:
                case '1':
                    course_name = input("Enter course name: ")
                    score = float(input("Enter course score: "))
                    student["course"].append({'name': course_name, 'score': score})
                    print(f"Course {course_name} added for student with ID {id}.")
                case '2':
                    course_name = input("Enter course name to update: ")
                    for course in student["course"]:
                        if course["name"] == course_name:
                            new_score = float(input("Enter new score: "))
                            course['score'] = new_score
                            print(f"Score for course {course_name} updated to {new_score}.")
                            return True
                        print(f"Course {course_name} not found for student with ID {id}.")
                case '3':
                    course_name = input("Enter course name to revoke: ")
                    for i, course in enumerate(student["course"]):
                        if course["name"] == course_name:
                            del student["course"][i]
                            print(f"Course {course_name} revoked for student with ID {id}.")
                            break
                    
                    print(f"Course {course_name} not found for student with ID {id}.")


            return True
    return False

def showMenu():
    print("\nStudent Management System")
    print("--"*20)
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")
    print("4. Update Student courses")



if __name__ == "__main__":
    while True:
        showMenu()
        choice = input("Enter your choice: ")

        match choice:
            case '1':
                id = input("Enter student ID: ")
                name = input("Enter student name: ")
                add_student(id, name)
            case '2':
                show_student()
            case '3':
                print("Exiting the program.")
                break   
            case '4':
                id = input ("Enter student ID: ")
                if update_student_course(id):
                    print (f"Student with ID {id} updated successfully.")
                else:
                    print (f"Student with ID {id} not exist.")
            case _:
                print("Invalid choice. Please try again.")


