print("==== COURSE REGISTRATION ====")
name =input("Enter student name:")

courses ={
    "1":("python",4,30),
    "2":("Maths",4,25),
    "3":("physics",3,30),
    "4":("English",2,24),
    "5":("MAC",4,30)
}
selected=[]
max_credits=10
print("==== Student Details====")
student_name=input("Enter student name:")
roll_no=input("Enter roll number:")
department=input("Enter Department:")

while True:
    print("\n 1. Show Courses")
    print("2. Register Course")
    print("3. View Registration")
    print("4. Search Course")
    print("5. Drop Course")
    print("6. Total Credits")
    print("7. View seat Availabillity")
    print("8. Registration Confirmation")
    print("9 student Details")
    print("10. Exit")

    choice =input("Enter your choice:")

    if choice =="1":
        print("Available Courses:")
        for key,value in courses.items():
            print(key,value[0],"-",value[1],"credits")

    elif choice =="2":
        num=input("Enter course number:")

        if num in courses and courses[num][0] not in selected:
            selected.append(courses[num][0])

            print("Course registered!")

        else:
            print("Invalid or already registered!")

    elif choice =="3":
        print("\n Student:",name)
        print("Courses:",selected)

    elif choice =="4":
        search=input("Enter course name to search:")
        found=False
        for key,value in courses.items():
            if search.lower() in value[0].lower():
                print("Course:",value[0])
                print("Credits:",value[1])
                found=True
            if not found:
                print("Course not found!")

    elif choice=="5":
        course_name=input("Enter course name to drop.")
        if course_name in selected:
            selected.remove(course_name)
            print("Course dropped successfully!")

        else:
            print("Course is not registered!")

    elif choice=="6":
        total=0

        for course in selected:
            for key,value in courses.items():
                if value[0]==course:
                    total +=value[1]

            print("Total Registered credits:",total)

    elif choice=="7":
        print("\n---- Seat Availabillity ---")
        for course_id,course in courses.items():
            print("Course ID:,course_id")
            print("course Name:",course[0])
            print("Available Seats:",course[2])

    elif choice=="8":
        print("===== REGISTRATION CONFIRMATION=====")
        for course in selected:
            print("Registered Course:",course)

        print("Registration confirmed!")

    elif choice=="9":
        print("\n--- Student Details----")
        print("Name:",student_name)
        print("Roll Number:",roll_no)
        print("Department:",department)


    elif choice == "10":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")