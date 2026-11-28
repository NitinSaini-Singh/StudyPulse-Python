import json
from datetime import date

file = "study.json"

def add_study():
    subject = input("Enter subject: ")
    hours = float(input("Enter study hours: "))

    data = []
    try:
        with open(file, "r") as f:
            data = json.load(f)
    except:
        pass

    data.append({
        "subject": subject,
        "hours": hours,
        "date": str(date.today())
    })

    with open(file, "w") as f:
        json.dump(data, f, indent=4)

    print("Study session saved!")

def report():
    try:
        with open(file, "r") as f:
            data = json.load(f)

        total = sum(x["hours"] for x in data)
        print("\nTotal study hours:", total)

        for x in data:
            print(x["subject"], "-", x["hours"], "hours", x["date"])

    except:
        print("No study records found.")

while True:
    print("\n1. Add Study Session")
    print("2. View Report")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_study()
    elif choice == "2":
        report()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
