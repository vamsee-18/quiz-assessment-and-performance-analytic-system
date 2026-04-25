# Stage 2: Menu System

while True:
    print("\n1. Register Student")
    print("2. Attempt Quiz")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        student_id = input("Enter ID: ")
        name = input("Enter Name: ")
        dept = input("Enter Dept: ")
        print("Registered Successfully!")

    elif choice == "2":
        print("Quiz will start soon...")

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
