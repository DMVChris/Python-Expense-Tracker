from expense import Expense
import calendar
import datetime


def main():
    print(f"Running Expense Tracker!...")
    x = menu_options()

    expense_file_path = "expense.csv"

    # New Addition of a Menu #
    if x == 1:
        new_budget = int(input("Set Budget Amount: "))
        save_budget(new_budget)  # Save new budget permanently
        budget = new_budget
        print(green(f"\nBudget has successfully been updated to: ${budget:.2f}"))
        menu()
        

    elif x == 2:
        # Get user input for expense.
        expense = get_user_expense()

        # Write their expense to a file.
        save_expense_to_file(expense, expense_file_path)

        # Read file and summarize expenses.
    elif x == 3:
        budget = load_budget()
        try:
            with open("expense.csv", "r") as f:
                summarize_expenses(expense_file_path, budget)
        except FileNotFoundError:
            print("\nError! Please return to menu and Set Expense!")
            main()

    else:
        print(f"{x} is a invalid election")
        main()

# Menu
def menu_options():
    app_functions = ["Set Budget", "Set Expense", "Summarize Monthly Expenses"]
    print( "Welcome to Expense Tracking!")
    for i, app_name in enumerate(app_functions):
       print(f"{i+1}. {app_name}") 
    
    while True:
        try:
            option = int(input("How can we assist you today?: "))
            return option
        except ValueError:
            print("\nInvalid input. Please enter the correct selection.\n")

# Retrieving Budget
def load_budget(file_path="budget.txt"):
    try:
        with open(file_path, "r") as f:
            return float(f.read().strip())
    except FileNotFoundError:
        print("\nError! Please return to Menu and Set Budget\n")
        main()

def save_budget(budget, file_path="budget.txt"):
    with open(file_path, "w") as f:
        f.write(str(budget))
   
def get_user_expense():
    print(f"Getting User Expense...")
    expense_name = input("Enter expense name: ")

    #expense_amount = float(input("Enter expense amount: "))
    while True:
        try:
            expense_amount = float(input("Enter expense amount: "))
            break
        except ValueError:
            print("\nInvalid input. Please enter a numeric value.\n")

    print(f"You've entered {expense_name}, {expense_amount}")

    expense_categories = [
        "Food", "Home", "Car", "Personal", "Education/Work", "Debt/Savings", "Misc"]
    
    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f"{i+1}. {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"
        selected_index = int(input(f"Enter a category number {value_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(name=expense_name, category=selected_category, amount=expense_amount)
            return new_expense
        else:
            print("Invalid category. Please try again!")

    
def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"Saving User Expense: {expense} to {expense_file_path}...")
    correct = str(input("\nIs everything correct with the input?(Y/N): ").capitalize())
    if correct == "Y":
        with open(expense_file_path, "a") as f:
            f.write(f"{expense.name}, {expense.amount}, {expense.category}\n")
            f.flush()
            menu()
    else:
        print("Please try again with the correct inputs")
        main()
    
    

def summarize_expenses(expense_file_path, budget):
    print(f"Summarizing User Expense...\n")
    expenses: list[Expense] = []
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_amount, expense_category = line.strip().split(",")
            line_expense = Expense(name=expense_name, amount=float(expense_amount), category=expense_category)
            expenses.append(line_expense)
    
    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount
    
    print(f"Budget for the month: ${budget:.2f}")
    print("Expenses By Category: ")
    for key, amount in amount_by_category.items():
        print(f" {key}: ${amount:.2f}")

    total_spent = sum([x.amount for x in expenses])
    print(f"\nTotal Spent: ${total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"Budget Remaining: ${remaining_budget:.2f}")

    now = datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    daily_budget = remaining_budget / remaining_days
    if daily_budget >= 0:
        print(green(f"Budget Per Day: ${daily_budget:.2f}"))
    else:
        print(red(f"Budget Per Day: ${daily_budget:.2f}"))
    menu()

def menu():
    while True:
        choice = input("\nWould you like to go back to the Menu? (Y/N): ").strip().upper()
        if choice == "Y":
            main()
            break
        elif choice == "N":
            print("\nThank you for using Expense Tracking!")
            exit()
        else:
            print("Incorrect selection. Please try again.")


def green(text):
    return f"\033[92m{text}\033[0m"

# Added red text
def red(text):
    return f"\033[91m{text}\033[0m"


if __name__ == "__main__":
    main()
