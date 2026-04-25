medical_cause = input("Did you have a medical cause? (Y/N): ").strip().upper()


if medical_cause == 'Y':
    print("You are allowed for the exam")
else:

    attendance = int(input("Enter the attendance of the student: "))

    if attendance >= 70:
        print("Allowed for the exam")
    else:
        print("Not allowed for the exam")