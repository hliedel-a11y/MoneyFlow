
from src.database import get_connection


def create_account(name):
    if not name.strip():
        print("Account name cannot be empty.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO accounts (name, balance) VALUES (?, ?)",
        (name.strip(), 0.0)
    )

    connection.commit()
    connection.close()

    print(f"Account '{name}' created successfully!")


def view_accounts():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, name, balance FROM accounts")
    accounts = cursor.fetchall()

    connection.close()

    if not accounts:
        print("No accounts found.")
        return

    print("\n========== YOUR ACCOUNTS ==========")

    for account in accounts:
        account_id, name, balance = account

        print(f"ID: {account_id}")
        print(f"Name: {name}")
        print(f"Balance: ${balance:.2f}")
        print("----------------------------------")
