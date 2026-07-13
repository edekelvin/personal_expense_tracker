expenses = []

def Display_menu():
    print("1. add a new expense")
    print("2. view all expenses")
    print("3. view spending summary")
    print("4. exit\n")


def add_expense():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("amount must be greater than zero")
                continue
            category = input("enter category: ")
            description = input("description: ")
            expenses.append({"amount": amount, "category": category, "description":description})
            print("expense added successfully\n")
            break
        except ValueError:
            print("invalid input! enter valid amount")
           



def view_expense():
    if not expenses:
        print("no expenses recorded")
        return

    for expense in expenses:
        print(f"Amount: {expense["amount"]}, category: {expense["category"]}, description: {expense["description"]}")        


def view_summary():
    if not expenses:
        print("no expenses recorded")
        return
    
    total_spend = 0
    category_totals = {}

    for expense in expenses:
        total_spend += expense["amount"]

        category = expense ["category"]
    
    if category in category_totals:
        category_totals[category] += expense["amount"]
    else:
        category_totals[category] = expense["amount"]
        print(f"Total spend: ${total_spend}")

    for category, amount in category_totals.items():
        print(f"{category}: ${amount}")           


while True:
    Display_menu()
    choice =  input("enter your choice(1-4): ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expense()
    elif choice == "3":
        view_summary()
    elif choice == "4":
        print("thank you  for using personal expense tracker")
        break
    else:
        print("invalid choice! select between 1 and 4")                    