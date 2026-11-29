
from datetime import date

from src.database import get_connection


def monthly_summary(year, month):
    try:
        start_date = date(year, month, 1)

        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

    except ValueError:
        print("Invalid year or month.")
        return

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                SUM(CASE
                    WHEN transaction_type = 'deposit'
                    THEN amount ELSE 0 END),

                SUM(CASE
                    WHEN transaction_type = 'withdrawal'
                    THEN amount ELSE 0 END),

                SUM(CASE
                    WHEN transaction_type = 'transfer_in'
                    THEN amount ELSE 0 END),

                SUM(CASE
                    WHEN transaction_type = 'transfer_out'
                    THEN amount ELSE 0 END)

            FROM transactions
            WHERE date >= ? AND date < ?
        """, (
            start_date.isoformat(),
            end_date.isoformat()
        ))

        results = cursor.fetchone()

        deposits = results[0] or 0
        withdrawals = results[1] or 0
        transfers_in = results[2] or 0
        transfers_out = results[3] or 0

        net_activity = deposits - withdrawals

        print("\n================================")
        print("        MONTHLY SUMMARY")
        print("================================")
        print(f"Month: {start_date.strftime('%B %Y')}")
        print("--------------------------------")
        print(f"Total Deposits: ${deposits:.2f}")
        print(f"Total Withdrawals: ${withdrawals:.2f}")
        print(f"Transfers In: ${transfers_in:.2f}")
        print(f"Transfers Out: ${transfers_out:.2f}")
        print("--------------------------------")
        print(f"Net Activity: ${net_activity:.2f}")
        print("================================")

    finally:
        connection.close()
