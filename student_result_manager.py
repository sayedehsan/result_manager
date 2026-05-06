students = {}

while True:
    print("\n Student Result Management System")
    print("1.Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    #add student
    if choice == '1':
        name = input("Enter student name: ")
        roll_number = input("Enter student roll number: ")
        mark = float(input("Enter student mark: "))
        students[roll_number] = {"name": name, "mark": mark}
        print(f"{name}\'s makrs added successfully!")

    elif choice == '2':
        if not students:
            print("No student records found.")
        else:
            print("\n Student Records:")
            for roll_number, details in students.items():
                print(f"Roll Number: {roll_number}, Name: {details['name']}, Mark: {details['mark']}")
    elif choice == "3":
        roll_number = input("Enter student roll number to check result: ")
        if roll_number in students:
            mark = students[roll_number]['mark']
            if mark >= 50:
                print(f"{students[roll_number]['name']} has passed with {mark} marks.")
            else:
                print(f"{students[roll_number]['name']} has failed with {mark} marks.")
        else:
            print("Student record not found.")
    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")            