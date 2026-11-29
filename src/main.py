
from src.database import initialize_database
from src.accounts import create_account, view_accounts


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

        if choice == "1":
            view_accounts()

        elif choice == "2":
            name = input("Enter account name: ")
            create_account(name)

        elif choice == "3":
            print("Deposit functionality coming soon!")

        elif choice == "4":
            print("Withdrawal functionality coming soon!")

        elif choice == "5":
            print("Transfer functionality coming soon!")

        elif choice == "6":
            print("Transaction history coming soon!")

        elif choice == "7":
            print("Monthly summary coming soon!")

        elif choice == "8":
            print("Thank you for using MoneyFlow!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()

