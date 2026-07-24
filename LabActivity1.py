def check_borrowing(overdue_books, status):

    if overdue_books == "yes":
        return "Not allowed: overdue books"

    elif status == "suspended":
        return "Not allowed: suspended account"

    else:
        return "Borrowing allowed"


def library_kiosk():

    allowed_students = 0

    while True:

        name = input("\nEnter student name (type exit to stop): ")

        if name.lower() == "exit":
            break

        overdue_books = input("Overdue books? (yes/no): ").lower()
        status = input("Status (active/suspended): ").lower()

        books = int(input("How many books do you want to borrow? "))

        result = check_borrowing(overdue_books, status)

        print(result)

        if result == "Borrowing allowed":

            if books <= 0:
                print("Invalid number of books")

            elif books > 3:
                print("Maximum is only 3 books")
                print("You can borrow 3 books")
                allowed_students += 1

            else:
                print("You can borrow", books, "book(s)")
                allowed_students += 1

    print("\nLibrary session ended")
    print("Students allowed to borrow:", allowed_students)


def check_fast_lane(minutes_left, items, teacher_pass):

    if teacher_pass:
        return "Fast lane approved"

    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"

    else:
        return "Use regular line"


def cafeteria_assistant():

    students_in_line = [
        {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
        {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
        {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
        {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True}
    ]

    approved = 0

    for student in students_in_line:

        result = check_fast_lane(
            student["minutes_left"],
            student["items"],
            student["teacher_pass"]
        )

        print(student["name"], "-", result)

        if result == "Fast lane approved":
            approved += 1
        else:
            print("Minutes left:", student["minutes_left"])
            print("Please use the regular line")

    print("\nTotal approved:", approved)


while True:

    print("\n=== MAIN MENU ===")
    print("1. Library Kiosk")
    print("2. Cafeteria Assistant")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        library_kiosk()

    elif choice == "2":
        cafeteria_assistant()

    elif choice == "3":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")