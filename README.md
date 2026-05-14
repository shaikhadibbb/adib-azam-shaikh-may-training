# Python Mini Project Solutions

This repository contains the solutions for a Python mini-project covering fundamental programming concepts including variables, data types, loops, conditionals, functions, and mutable vs. immutable behaviors.

## Included Files

### 1. Student Result Analyzer (`q1_result_analyzer.py`)
A script that analyzes a student's marks.
- **Topics Covered:** Variables, data types, `if-elif-else`, `for` loops, lists, functions.
- **Features:** Calculates total and average marks, assigns a grade based on rules, and identifies subjects with a score below 40.

### 2. Library Book Management System (`q2_library_system.py`)
A small library management system demonstrating the appropriate use of various Python data structures.
- **Topics Covered:** Dictionaries, lists, sets, tuples, `while` loops, functions.
- **Features:** 
  - Uses a `dict` for fast book lookups.
  - Uses a `tuple` for immutable book details.
  - Uses a `list` to maintain the order of borrowed books.
  - Uses a `set` to automatically prevent duplicate member registrations.

### 3. Shopping Cart with Default & Mutable Pitfalls (`q3_shopping_cart.py`)
A concept-heavy program focusing on function arguments and memory behavior.
- **Topics Covered:** Default parameters, mutable vs immutable arguments, pass-by-reference.
- **Features:** 
  - Demonstrates the dangerous bug associated with using mutable default arguments (e.g., `cart=[]`).
  - Implements the correct fix using `cart=None`.
  - Simulates a shopping cart system.
  - Demonstrates and handles the `TypeError` caused by attempting to mutate a `tuple`.
