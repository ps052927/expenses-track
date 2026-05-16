import csv
FILE_NAME = "expenses.csv"
def create_file():

    try:
        file = open(FILE_NAME, "expenses")
        file.close()
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Date", "Product_name", "Category", "Amount", "Description"]
            )

    except:
        pass

def add_expense():

    print("\nADD EXPENSE")
    date = input("Enter Date: ")
    Product_name = input("Enter product name: ")
    category = input("Enter Category: ")
    amount = input("Enter Amount: ")
    description = input("Enter Description: ")
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print("Expense Added Successfully")

def view_expenses():
    print("\nALL EXPENSES\n")
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except:
        print("File Not Found")
a
def total_expense():
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                total = total + float(row[2])
        print("\nTotal Expense =", total)
    except:
        print("Error")
 
def category_report():
    data = {}
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                category = row[1]
                amount = float(row[2])
                if category in data:
                    data[category] = data[category] + amount
                else:
                    data[category] = amount
        print("\nCATEGORY REPORT\n")
        for category in data:
            print(category, "=", data[category])

    except:

        print("Error")

create_file()

while True:

    print("\n")
    print("***** EXPENSE TRACKER ******")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Report")
    print("5. Exit")
    choice = input("Enter Choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_report()
    elif choice == "5":
        print("Program Closed")
        break
    else:
        print("Wrong Choice")
