from src.transactions import transaction_history
from src.reports import monthly_summary
from src.database import initialize_database
from src.accounts import create_account, view_accounts
from src.transactions import deposit, withdraw, transfer, transaction_history


def display_menu():
    print("\n================================")
    print("       MONEYFLOW TRACKER")
    print("================================")
    print("1. View Accounts")
    print("2. Create Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transfer Money")
    print("6. Transaction History")
    print("7. Monthly Summary")
    print("8. Exit")
    print("================================")


def main():
    initialize_database()

    while True:
        display_menu()

        choice = input("Select an option: ")

        try:
            if choice == "1":
                view_accounts()

            elif choice == "2":
                name = input("Enter account name: ")
                create_account(name)

            elif choice == "3":
                account_id = int(input("Enter account ID: "))
                amount = float(input("Enter deposit amount: "))
                deposit(account_id, amount)

            elif choice == "4":
                account_id = int(input("Enter account ID: "))
                amount = float(input("Enter withdrawal amount: "))
                withdraw(account_id, amount)

            elif choice == "5":
                from_account = int(input("Enter source account ID: "))
                to_account = int(input("Enter destination account ID: "))
                amount = float(input("Enter transfer amount: "))
                transfer(from_account, to_account, amount)

            elif choice == "6":
                account_id = int(input("Enter account ID: "))
                transaction_history(account_id)

            elif choice == "7":
                year = int(input("Enter year (YYYY): "))
                month = int(input("Enter month (1-12): "))
                monthly_summary(year, month)

            elif choice == "8":
                print("Thank you for using MoneyFlow!")
                break

            else:
                print("Invalid option. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()

