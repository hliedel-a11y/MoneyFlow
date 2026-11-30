
import math
from datetime import datetime

from src.database import get_connection


def deposit(account_id, amount):
    """Add money to an account."""

    if not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount <= 0:
        print("Error: Deposit amount must be positive.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM accounts WHERE id = ?",
            (account_id,)
        )

        if cursor.fetchone() is None:
            print("Error: Account does not exist.")
            return False

        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, account_id)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                account_id,
                "deposit",
                amount,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Deposit"
            )
        )

        connection.commit()
        print("Deposit completed successfully!")
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def withdraw(account_id, amount):
    """Remove money from an account."""

    if not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount <= 0:
        print("Error: Withdrawal amount must be positive.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (account_id,)
        )

        account = cursor.fetchone()

        if account is None:
            print("Error: Account does not exist.")
            return False

        if account[0] < amount:
            print("Error: Insufficient funds.")
            return False

        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, account_id)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                account_id,
                "withdrawal",
                amount,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Withdrawal"
            )
        )

        connection.commit()
        print("Withdrawal completed successfully!")
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def transfer(from_account, to_account, amount):
    """Transfer money between two accounts."""

    if from_account == to_account:
        print("Error: Cannot transfer money to the same account.")
        return False

    if not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount <= 0:
        print("Error: Transfer amount must be positive.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Check source account
        cursor.execute(
            "SELECT balance FROM accounts WHERE id = ?",
            (from_account,)
        )

        source = cursor.fetchone()

        # Check destination account
        cursor.execute(
            "SELECT id FROM accounts WHERE id = ?",
            (to_account,)
        )

        destination = cursor.fetchone()

        if source is None or destination is None:
            print("Error: One or both accounts do not exist.")
            return False

        if source[0] < amount:
            print("Error: Insufficient funds.")
            return False

        # Remove money from source account
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ?",
            (amount, from_account)
        )

        # Add money to destination account
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_account)
        )

        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Record outgoing transfer
        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                from_account,
                "transfer_out",
                amount,
                date,
                f"Transfer to account {to_account}"
            )
        )

        # Record incoming transfer
        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                to_account,
                "transfer_in",
                amount,
                date,
                f"Transfer from account {from_account}"
            )
        )

        connection.commit()
        print("Transfer completed successfully!")
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def transaction_history(account_id):
    """Display the transaction history for an account."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT transaction_type, amount, date, description
            FROM transactions
            WHERE account_id = ?
            ORDER BY id DESC
            """,
            (account_id,)
        )

        transactions = cursor.fetchall()

        if not transactions:
            print("No transactions found.")
            return []

        print("\nTransaction History")
        print("-----------------------------")

        for transaction in transactions:
            transaction_type, amount, date, description = transaction

            print(f"Type: {transaction_type}")
            print(f"Amount: ${amount:.2f}")
            print(f"Date: {date}")
            print(f"Description: {description}")
            print("-----------------------------")

        return transactions

    finally:
        connection.close()
