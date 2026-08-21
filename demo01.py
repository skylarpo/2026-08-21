students = []


def add_student(id, name):
    if check_student_exists(id):
        print(f"Student with ID {id} already exists.")
        return
    student = {'id': id, 'name': name, 'chinese': None, 'math': None, 'english': None}
    students.append(student)

def show_student():
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Chinese: {student['chinese']}, Math: {student['math']}, English: {student['english']}")

def check_student_exists(id):
    for student in students:
        if student['id'] == id:
            return True
    return False

def update_student_score(id, chinese, math, english):
    for student in students:
        if student['id'] == id:
            student['chinese'] = chinese
            student['math'] = math
            student['english'] = english
            return True
    return False

def showMenu():
    print("\nStudent Management System")
    print("--"*20)
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")
    print("4. Update Student Scores")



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
                chinese = float (input("Enter Chinese score : ") )
                math = float (input("Enter Math score : ") )
                english = float (input("Enter English score : ") )
                if update_student_score(id, chinese, math, english):
                    print (f"Student with ID {id} updated successfully.")
                else:
                    print (f"Student with ID {id} not found.")
            case _:
                print("Invalid choice. Please try again.")


# def update_student_score(id, chinese=None, math=None, english=None):
#     for student in students:
#         if student['id'] == id:
#             if chinese is not None:
#                 student['chinese'] = chinese
#             if math is not None:
#                 student['math'] = math
#             if english is not None:
#                 student['english'] = english
#             break
        # elif choice == '2':
        #     show_student()
        # elif choice == '3':
        #     print("Exiting the program.")
        #     break
        # else:
        #     print("Invalid choice. Please try again.")