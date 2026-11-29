
import math
import sqlite3
from datetime import datetime

from src.database import get_connection


def deposit(account_id, amount):
    if not math.isfinite(amount) or amount <= 0:
        print("Deposit amount must be greater than zero.")
        return

    connection = get_connection()

    try:
        with connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT balance FROM accounts WHERE id = ?",
                (account_id,)
            )

            account = cursor.fetchone()

            if account is None:
                print("Account not found.")
                return

            new_balance = round(account[0] + amount, 2)

            cursor.execute(
                "UPDATE accounts SET balance = ? WHERE id = ?",
                (new_balance, account_id)
            )

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, date, description)
                VALUES (?, ?, ?, ?, ?)
            """, (
                account_id,
                "deposit",
                amount,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Money deposited"
            ))

        print(f"Successfully deposited ${amount:.2f}.")

    except sqlite3.Error as error:
        print(f"Database error: {error}")

    finally:
        connection.close()


def withdraw(account_id, amount):
    if not math.isfinite(amount) or amount <= 0:
        print("Withdrawal amount must be greater than zero.")
        return

    connection = get_connection()

    try:
        with connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT balance FROM accounts WHERE id = ?",
                (account_id,)
            )

            account = cursor.fetchone()

            if account is None:
                print("Account not found.")
                return

            if amount > account[0]:
                print("Insufficient funds.")
                return

            new_balance = round(account[0] - amount, 2)

            cursor.execute(
                "UPDATE accounts SET balance = ? WHERE id = ?",
                (new_balance, account_id)
            )

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, date, description)
                VALUES (?, ?, ?, ?, ?)
            """, (
                account_id,
                "withdrawal",
                amount,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Money withdrawn"
            ))

        print(f"Successfully withdrew ${amount:.2f}.")

    except sqlite3.Error as error:
        print(f"Database error: {error}")

    finally:
        connection.close()


def transfer(from_account, to_account, amount):
    if from_account == to_account:
        print("You cannot transfer money to the same account.")
        return

    if not math.isfinite(amount) or amount <= 0:
        print("Transfer amount must be greater than zero.")
        return

    connection = get_connection()

    try:
        with connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT balance FROM accounts WHERE id = ?",
                (from_account,)
            )
            source = cursor.fetchone()

            cursor.execute(
                "SELECT balance FROM accounts WHERE id = ?",
                (to_account,)
            )
            destination = cursor.fetchone()

            if source is None or destination is None:
                print("One or both accounts could not be found.")
                return

            if amount > source[0]:
                print("Insufficient funds.")
                return

            cursor.execute(
                "UPDATE accounts SET balance = ? WHERE id = ?",
                (round(source[0] - amount, 2), from_account)
            )

            cursor.execute(
                "UPDATE accounts SET balance = ? WHERE id = ?",
                (round(destination[0] + amount, 2), to_account)
            )

            transaction_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, date, description)
                VALUES (?, ?, ?, ?, ?)
            """, (
                from_account,
                "transfer_out",
                amount,
                transaction_date,
                f"Transfer to account {to_account}"
            ))

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, date, description)
                VALUES (?, ?, ?, ?, ?)
            """, (
                to_account,
                "transfer_in",
                amount,
                transaction_date,
                f"Transfer from account {from_account}"
            ))

        print(f"Successfully transferred ${amount:.2f}.")

    except sqlite3.Error as error:
        print(f"Database error: {error}")

    finally:
        connection.close()


def transaction_history(account_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT transaction_type, amount, date, description
            FROM transactions
            WHERE account_id = ?
            ORDER BY date DESC, id DESC
        """, (account_id,))

        transactions = cursor.fetchall()

        if not transactions:
            print("No transactions found for this account.")
            return

        print("\n========== TRANSACTION HISTORY ==========")

        for transaction in transactions:
            transaction_type, amount, date, description = transaction

            print(f"Type: {transaction_type}")
            print(f"Amount: ${amount:.2f}")
            print(f"Date: {date}")
            print(f"Description: {description}")
            print("----------------------------------------")

    except sqlite3.Error as error:
        print(f"Database error: {error}")

    finally:
        connection.close()
