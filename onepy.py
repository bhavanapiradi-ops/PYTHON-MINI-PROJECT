students = {
    1: ("K.Nandini", 19, "Female", "Python"),
    2: ("Divya", 19, "Female", "Data Science"),
    3: ("Bhavana", 20, "Female", "Machine Learning"),
    4: ("P.Nandini", 20, "Female", "Python"),
    5: ("Gagana", 20, "Female", "Data Science"),
    6: ("Jayasree", 19, "Female", "Computer Science")
}

while True:
    print("\n===== PYTHON MINI PROJECT =====")
    print("1. Display Students")
    print("2. Select Student")
    print("3. Create Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Display Students
    if choice == 1:
        print("-" * 70)
        print(f"{'ID':<5}{'Name':<15}{'Age':<10}{'Gender':<12}{'Course':<20}")
        print("-" * 70)

        for sid, data in students.items():
            print(f"{sid:<5}{data[0]:<15}{data[1]:<10}{data[2]:<12}{data[3]:<20}")

        print("-" * 70)

    # Select Student
    elif choice == 2:
        sid = int(input("Enter Student ID: "))

        if sid in students:
            data = students[sid]

            print("-" * 70)
            print(f"{'ID':<5}{'Name':<15}{'Age':<10}{'Gender':<12}{'Course':<20}")
            print("-" * 70)

            print(f"{sid:<5}{data[0]:<15}{data[1]:<10}{data[2]:<12}{data[3]:<20}")

            print("-" * 70)
        else:
            print("Student not found")

    # Create Student
    elif choice == 3:
        sid = int(input("Enter Student ID: "))

        if sid in students:
            print("Student ID already exists")
        else:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            gender = input("Enter Gender: ")
            course = input("Enter Course: ")

            students[sid] = (name, age, gender, course)
            print("Student added successfully")

    # Update Student
    elif choice == 4:
        sid = int(input("Enter Student ID: "))

        if sid in students:
            name = input("Enter New Name: ")
            age = int(input("Enter New Age: "))
            gender = input("Enter New Gender: ")
            course = input("Enter New Course: ")

            students[sid] = (name, age, gender, course)
            print("Student updated successfully")
        else:
            print("Student not found")

    # Delete Student
    elif choice == 5:
        sid = int(input("Enter Student ID: "))

        if sid in students:
            del students[sid]
            print("Student deleted successfully")
        else:
            print("Student not found")

    # Exit
    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")