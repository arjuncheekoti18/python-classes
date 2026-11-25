phrase = input("Enter a phrase: ").lower()
print("a:", phrase.count("a"))
print("e:", phrase.count("e"))
print("i:", phrase.count("i"))
print("o:", phrase.count("o"))
print("u:", phrase.count("u"))

word = input("Word: ")
letter = input("Letter: ")
if letter in word:
    print("First index:", word.index(letter))
    print("Last index:", word.rindex(letter))
else:
    print(f"{letter} is not in {word}")

word = input("Word: ")
letter = input("Letter: ")
if letter in word:
    print("First index:", word.index(letter))
    print("Last index:", word.rindex(letter))
else:
    print(f"{letter} is not in {word}")

cards = [
    {"difficulty": "easy", "hint": "fruit", "name": "mango"},
    {"difficulty": "hard", "hint": "planet", "name": "jupiter"},
    {"difficulty": "easy", "hint": "sport", "name": "golf"},
    {"difficulty": "medium", "hint": "instrument", "name": "guitar"}
]
difficulty = input("Difficulty: ")
found = False
for card in cards:
    if card["difficulty"] == difficulty:
        blanks = "_ " * len(card["name"])
        print(f"Hint: {card['hint']} | {blanks.strip()}")
        found = True
if not found:
    print("No cards for that level")

birthdays = {}
while True:
    print("Menu: 1 Add | 2 Display all | 3 Get DOB | 4 DOB by month | 5 Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Name: ")
        date = int(input("Date: "))
        month = int(input("Month: "))
        year = int(input("Year: "))
        if month < 1 or month > 12:
            print("Invalid month")
        else:
            birthdays[name] = {
                "name": name,
                "date": date,
                "month": month,
                "year": year
            }
            print("Record created successfully")
    elif choice == 2:
        if not birthdays:
            print("No records yet")
        else:
            for person in birthdays.values():
                print("Name:", person["name"])
                print("Date:", person["date"])
                print("Month:", person["month"])
                print("Year:", person["year"])
                print("==============")
    elif choice == 3:
        search_name = input("Enter a name: ")
        if search_name in birthdays:
            person = birthdays[search_name]
            print("Date of Birth:")
            print("Day:", person["date"])
            print("Month:", person["month"])
            print("Year:", person["year"])
        else:
            print(f"No record found for {search_name}")
    elif choice == 4:
        month = int(input("Enter a month number (1-12): "))
        if month < 1 or month > 12:
            print("Invalid month")
        else:
            found = False
            for person in birthdays.values():
                if person["month"] == month:
                    found = True
                    print("Name:", person["name"])
                    print("Date:", person["date"])
                    print("Month:", person["month"])
                    print("Year:", person["year"])
                    print("==============")
            if not found:
                print("No records for that month")
    elif choice == 5:
        print("Exiting..")
        break
    else:
        print("Invalid choice")