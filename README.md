
# MoneyFlow

## Overview

MoneyFlow is a command-line personal finance tracker built with Python and SQLite. It allows users to create accounts, manage balances, record transactions, transfer money between accounts, and view monthly financial summaries.

The project uses Docker to make the application easier to build and run in a consistent environment.

## Features

- **Create Accounts:** Create and manage multiple financial accounts.
- **View Accounts:** Display account names, IDs, and current balances.
- **Deposit Money:** Add money to an account.
- **Withdraw Money:** Remove money from an account while checking for sufficient funds.
- **Transfer Money:** Transfer money between two accounts.
- **Transaction History:** View deposits, withdrawals, and transfers.
- **Monthly Summary:** View monthly deposits, withdrawals, and transfers.
- **SQLite Database:** Store account and transaction information.
- **Docker Support:** Build and run the application inside a Docker container.

## Technologies Used

- Python 3.12
- SQLite
- Docker
- Git and GitHub

## Project Structure

```text
MoneyFlow/
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── data/
│   └── moneyflow.db
└── src/
    ├── __init__.py
    ├── main.py
    ├── database.py
    ├── accounts.py
    ├── transactions.py
    └── reports.py
```

## Requirements

To run MoneyFlow without Docker, you need:

- Python 3.12 or newer
- SQLite3

To run MoneyFlow with Docker, you need:

- Docker Desktop or Docker Engine

## Running Without Docker

1. Clone the repository:

   ```bash
   git clone https://github.com/hliedel-a11y/MoneyFlow?utm_source=chatgpt.com
   ```

2. Navigate into the project directory:

   ```bash
   cd MoneyFlow
   ```

3. Start the application:

   ```bash
   python3 -m src.main
   ```

## Running With Docker

1. Build the Docker image:

   ```bash
   docker build -t moneyflow .
   ```

2. Run the application:

   ```bash
   docker run -it --rm -v "$(pwd)/data:/app/data" moneyflow
   ```

The Docker volume keeps the SQLite database stored in the project's `data` directory so account and transaction information can persist between runs.

## Application Menu

When the application starts, the following menu is displayed:

```
================================
       MONEYFLOW TRACKER
================================
1. View Accounts
2. Create Account
3. Deposit Money
4. Withdraw Money
5. Transfer Money
6. Transaction History
7. Monthly Summary
8. Exit
================================
```

Select an option by entering its corresponding number.

## Database

MoneyFlow uses SQLite to store information in `data/moneyflow.db`.

The database contains two main tables:

### Accounts

Stores account information:

- Account ID
- Account name
- Current balance

### Transactions

Stores transaction information:

- Transaction ID
- Account ID
- Transaction type
- Transaction amount
- Date and time
- Description

## Error Handling

MoneyFlow includes basic input validation and error handling, including:

- Preventing empty account names.
- Preventing deposits, withdrawals, and transfers of zero or negative amounts.
- Preventing withdrawals that exceed the available balance.
- Preventing transfers between the same account.
- Checking whether account IDs exist.
- Handling invalid menu selections and numeric input.

## Future Improvements

Potential improvements include:

- Adding transaction categories.
- Exporting transaction history to CSV.
- Adding account deletion.
- Creating graphical reports and spending charts.
- Improving input validation and reporting.

## Author

Harrison Liedel

## Project Purpose

MoneyFlow was developed as a programming project to practice Python programming, database management, modular code organization, Docker, and version control with Git.
