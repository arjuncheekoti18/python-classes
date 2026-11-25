birthdays = {}
while True:
    print("\nBirthday Directory")
    print("1. Add a record")
    print("2. Display all the records")
    print("3. Get DOB")
    print("4. DOB by month")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Name: ")
        day = int(input("Date: "))
        month = int(input("Month: "))
        year = int(input("Year: "))
        if month < 1 or month > 12:
            print("Invalid month! Month should be between 1 and 12.")
            continue
        birthdays[name] = {
            "name": name,
            "date": day,
            "month": month,
            "year": year
        }
        print("Record created successfully")
    elif choice == "2":
        if not birthdays:
            print("No records found.")
        else:
            for record in birthdays.values():
                print(f"Name: {record['name']}")
                print(f"Date: {record['date']}")
                print(f"Month: {record['month']}")
                print(f"Year: {record['year']}")
                print("==============")
    elif choice == "3":
        name = input("Enter a name: ")
        if name in birthdays:
            record = birthdays[name]
            print("Date of Birth:")
            print(f"Day: {record['date']}")
            print(f"Month: {record['month']}")
            print(f"Year: {record['year']}")
        else:
            print("Record not found.")
    elif choice == "4":
        month = int(input("Enter a month number (1-12): "))
        if month < 1 or month > 12:
            print("Invalid month! Month should be between 1 and 12.")
            continue
        found = False
        for record in birthdays.values():
            if record["month"] == month:
                print(f"Name: {record['name']}")
                print(f"Date: {record['date']}")
                print(f"Month: {record['month']}")
                print(f"Year: {record['year']}")
                print("==============")
                found = True
        if not found:
            print("No birthdays found for this month.")
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")