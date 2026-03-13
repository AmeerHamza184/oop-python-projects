# Library Management System

## Description

This project implements a simple library management backend using Object Oriented Programming in Python.

The system supports adding books, registering members, borrowing books, returning books, and calculating fines for late returns.

## OOP Concepts Used

Encapsulation  
Inheritance  
Abstraction  
Polymorphism  
Composition  

## Project Structure

oop-library-system

src/
models.py
library.py

tests/
test_library.py

cli.py
README.md

## How to Run

Run CLI:

python cli.py

## Run Tests

python -m unittest discover tests

## Assumptions

A member can borrow a maximum of 3 books.

Books cannot be borrowed if already borrowed.

Fine starts after 7 days.