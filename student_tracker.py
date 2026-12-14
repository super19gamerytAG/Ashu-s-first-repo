
# STUDENT DASHBOARD

students = {
    "ASHU": [[82, 78, 80, 84, 85, 79], 85,
             ["Paid", "Paid", "Due", "Paid"]],

    "ADI": [[98, 95, 97, 99, 96, 98], 95,
            ["Paid", "Paid", "Paid", "Paid"]],

    "ADITYA": [[68, 72, 65, 70, 75, 69], 78,
               ["Paid", "Due", "Paid", "Due"]],

    "HIMANSHU": [[60, 65, 70, 62, 72, 66], 74,
                 ["Due", "Paid", "Due", "Paid"]],

    "KHUSHI": [[42, 38, 45, 35, 50, 40], 69,
              ["Due", "Due", "Due", "Due"]]
}

subjects = ["Maths", "English", "SST", "Science", "Physical", "Hindi"]
fees = ["College", "Transport", "Exam", "Activities"]

while True:

    print("\n===== STUDENT DASHBOARD =====")
    print("1. Attendance Tracker")
    print("2. Marks Tracker")
    print("3. Fee Tracker")
    print("4. Student Information")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "5":
        print("Thank you!")
        break

    elif choice in ["1", "2", "3", "4"]:

        name = input("Enter student name: ").upper()

        if name not in students:
            print("Student not found!")
            continue

        marks, attendance, fee_status = students[name]
        percentage = sum(marks) / 6

        # ATTENDANCE
        if choice in ["1", "4"]:
            print("\nAttendance:", attendance, "%")
            print("Status:", "Safe" if attendance >= 75 else "Shortage")

        # MARKS
        if choice in ["2", "4"]:
            print("\nStudent:", name)

            for sub, mark in zip(subjects, marks):
                print(sub, ":", mark)

            print("Total Marks:", sum(marks), "/600")
            print("Percentage:", round(percentage, 2), "%")

            if percentage >= 85:
                print("Performance: Topper")
            elif percentage >= 70:
                print("Performance: Above Average")
            elif percentage >= 50:
                print("Performance: Average")
            else:
                print("Performance: Below Average")

        # FEES
        if choice in ["3", "4"]:
            print("\nFee Details:")

            for fee, status in zip(fees, fee_status):
                print(fee, "Fee -", status)

            print("T.Fee -", "Paid" if all(
                x == "Paid" for x in fee_status
            ) else "Due")

    else:
        print("Invalid choice!")
