print("==== COURSE REGISTRATION ====")
name =input("Enter student name:")

courses ={
    "1":("python",4),
    "2":("Maths",4),
    "3":("physics",3),
    "4":("English",2),
    "5":("MAC",4)
}
selected=[]
max_credits=10

while True:
    print("\n 1. Show Courses")
    print("2. Register Course")
    print("3. View Registration")
    print("4. Search Course")
    print("5. Drop Course")
    print("6. Total Credits")
    print("7. View seat Availabillity")
    print("8. Exit")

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

    elif choice=="7":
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
        for cid,course in courses.items():
            print()(course["name"],"Available seats:",course["seats"])

    elif choice == "8":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")