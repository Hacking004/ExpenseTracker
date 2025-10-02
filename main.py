from datetime import date
import csv
import os

def add_expense():
    # user input for the expense details
    Date = input("Enter the date (YYYY-MM-DD): ").strip()

    if Date:
        try:
            year, month, day = map(int, Date.split('-'))
            Date = date(year, month, day).isoformat()
        except ValueError:
            print("Invalid date! Using today's date instead.")
            Date = date.today().isoformat()
    else:
        Date = date.today().isoformat()

    # loop until valid amount is entered
    while True:
        try:
            amount = float(input("Enter the amount: "))
            break
        except ValueError:
            print("Invalid amount! Please enter a numeric value.")

    # category selection
    categories = ["Food", "Transport", "Shopping", "Bills", "Entertainment"]
    while True:
        print("\nSelect the category:")
        for i, cat in enumerate(categories, 1):
            print(f"{i}. {cat}")
        category_input = input("Enter choice (1-5) or category name: ").strip().capitalize()

        if category_input.isdigit() and 1 <= int(category_input) <= len(categories):
            category = categories[int(category_input) - 1]
            break
        elif category_input in categories:
            category = category_input
            break
        else:
            print("Invalid choice! Please try again.")

    # description
    description = input("Enter the description: ")

    # writing the expense details to a CSV file
    file_exists = os.path.isfile('expenses.csv')
    with open('expenses.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:  # write header if file doesn't exist
            writer.writerow(["Date", "Amount", "Category", "Description"])
        writer.writerow([Date, amount, category, description])

    print("Expense added successfully!")



def daily_report():
        
    total = 0.0

        # reading the expense details from the CSV file
    with open('expenses.csv', mode='r', newline='') as file:
        reader = csv.reader(file)

            # filtering and displaying the expenses for the given date
        user_date = input("Enter the date (YYYY-MM-DD): ").strip()

        if user_date:
            try:
                year, month, day = map(int, user_date.split('-'))
                user_date = date(year, month, day).isoformat()
            except ValueError:
                print("Invalid date! Using today's date instead.")
                user_date = date.today().isoformat()
        else:
            # if user presses Enter without typing
            user_date = date.today().isoformat()

        for row in reader:
            if row[0] == user_date:
                print(row)
                try:
                    total += float(row[1])
                except ValueError:
                    print(f"Skipping invalid amount: {row[1]}")
        print("Today's Total Expences are: ", total)


def monthly_report():

    # reading the expense details from the CSV file
    with open('expenses.csv', mode='r', newline='') as file:
        reader = csv.reader(file)

        total = 0.0
        user_year = input("Enter the year (YYYY) for the report: ")
        user_month = input("Enter the month (MM) for the report: ")

        # filtering and displaying the expenses for the given month
        for row in reader:

            try:
                year, month, day = row[0].split('-')
            except ValueError:
                print(f"Skipping invalid date format: {row[0]}")
                continue

            if year == user_year and month == user_month:
                print(row)
                try:
                    total += float(row[1])
                except ValueError:
                    print(f"Skipping invalid amount: {row[1]}")

        print(f"Total expenses for {user_month}-{user_year} are: ", total)


def category_report():
    with open('expenses.csv', mode='r', newline='') as file:
        reader = csv.reader(file)

        total = 0.0
        found = False
        # user input for the category
        user_category = input("Enter the category for the report (Food, Transport, Shopping, Bills, Entertainment): ").strip().capitalize()


        # filtering and displaying the expenses for the given category    
        for row in reader:
            if row[2] == user_category:
                found = True
                print(row)
                try:
                    total += float(row[1])
                except ValueError:
                    print(f"Skipping invalid amount: {row[1]}")
        if found:
            print(f"\nTotal expenses for category '{user_category}': {total:.2f}")
        else:
            print(f"\nNo expenses found in category '{user_category}'.")


def main():

    # asking user for the input and showing the options
    while True:
        print("Press 1 to add expence")
        print("Press 2 to view daily report")
        print("Press 3 to view monthly report")
        print("Press 4 to view catory report")
        print("Press 5 to exit")

        user_Input = input("Enter your choice: ")
        if user_Input == "5":
            print("Exiting the program...")
            break
        elif user_Input == "1":
            add_expense()
        elif user_Input == "2":
            daily_report()
        elif user_Input == "3":
            monthly_report()
        elif user_Input == "4":
            category_report()
        else:
            print("Invalid input! Please try again.")


if __name__ == "__main__":
    main()