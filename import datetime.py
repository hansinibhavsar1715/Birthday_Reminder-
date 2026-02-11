import datetime
import json
from collections import defaultdict

#Managing birthday data 
def add_birthday(birthdays, name, date):
    birthdays[name] = date
    return birthdays

def save_birthdays(birthdays, filename='birthdays.json'):
    with open(filename, 'w') as f:
        json.dump(birthdays, f)

def load_birthdays(filename='birthdays.json'):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    
#Implementing Remainder system 
def days_until_birthday(birthday, current_date):
    next_birthday = datetime.datetime.strptime(birthday, "%Y-%m-%d").date().replace(year=current_date.year)
    if next_birthday < current_date:
        next_birthday = next_birthday.replace(year=current_date.year + 1)
    return (next_birthday - current_date).days

def get_upcoming_birthdays(birthdays, current_date, days_ahead=7):
    upcoming = defaultdict(list)
    for name, birthday in birthdays.items():
        days_until = days_until_birthday(birthday, current_date)
        if days_until <= days_ahead:
            upcoming[days_until].append((name, birthday))
    return upcoming 

def print_reminders(upcoming):
    for days, birthdays in sorted(upcoming.items()):
        if days == 0:
            print("Today's birthdays:")
        elif days == 1:
            print("Tomorrow's birthdays:")
        else:
            print(f"Birthdays in {days} days:")
        for name, date in birthdays:
            print(f"  - {name} ({date})")
        print()

#Putting it all together 
def print_all_birthdays(birthdays):
    if not birthdays:
        print("No birthdays stored.")
    else:
        print("All stored birthdays:")
        for name, date in sorted(birthdays.items()):
            print(f"  - {name}: {date}")

def main():
    birthdays = load_birthdays()
    
    while True:
        print("\nBirthday Reminder System")
        print("1. Add a birthday")
        print("2. View upcoming birthdays")
        print("3. View all birthdays")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            name = input("Enter name: ")
            date = input("Enter birthday (YYYY-MM-DD): ")
            birthdays = add_birthday(birthdays, name, date)
            save_birthdays(birthdays)
            print(f"Birthday added for {name}")
        elif choice == '2':
            current_date = datetime.date.today()  # Use today's date
            upcoming = get_upcoming_birthdays(birthdays, current_date)
            if upcoming:
                print_reminders(upcoming)

            else:
                print("No upcoming birthdays in the next 7 days.")
        elif choice == '3':
            print_all_birthdays(birthdays)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

