# Mini Banking System (OOP Project)

## Project Title

Mini Banking System using Object Oriented Programming in Python.

## Short Description

This project implements a simple banking backend system. It allows users to open accounts, deposit money, withdraw money, transfer funds between accounts, and view transaction history.

The goal of this project is to practice Object Oriented Programming concepts and write clean, modular, and testable Python code.

## OOP Concepts Used

The following Object Oriented Programming concepts are used in this project:

* Encapsulation (balance is kept private inside the Account class)
* Inheritance (SavingsAccount and CurrentAccount inherit from Account)
* Polymorphism (withdraw() behaves differently for each account type)
* Abstraction (Account class defines common behavior)
* Separation of Concerns (business logic and CLI are separated)

## Project Structure

oop-banking-system/

src/
    bank.py

tests/
    test_bank.py

cli.py
README.md
.gitignore

## How to Run the Program

Open terminal in the project folder and run:

python cli.py

This will start the command line interface for the banking system.

## How to Run Unit Tests

To run all unit tests:

python -m unittest discover tests

This will execute all tests inside the tests folder.

## Assumptions

* Deposit and withdrawal amounts must be positive.
* Savings accounts cannot go below zero balance.
* Current accounts allow overdraft up to the defined limit.
* Transfers cannot be made to the same account.
* Each account has a unique account ID.

## Author

OOP Practice Project for Python.
