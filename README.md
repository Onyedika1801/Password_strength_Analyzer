# Password Strength Analyzer

A simple Python command-line application that analyzes password strength based on common password requirements.

## Features

- Checks whether a password contains a number.
- Checks for special characters.
- Checks for uppercase letters.
- Checks for lowercase letters.
- Scores password length.
- Calculates an overall password score out of 7.
- Classifies passwords as Very Weak, Weak, Moderate, Strong, or Very Strong.
- Provides suggestions for improving weak passwords.
- Allows the user to analyze multiple passwords in one session.

## How to Run

Make sure Python is installed, then run:

```bash
python mini.py
```

## Example

```text
Enter your password: Example123?

Password Analysis
-----------------
✓ Password contains a number
✓ Password contains a special character
✓ Password contains an uppercase letter
✓ Password contains a lowercase letter
✓ Password length score: 2/3
Password score: 6/7
Password strength: Strong
```

## Technologies

- Python
- Command Line Interface (CLI)

## Purpose

This project was built as a beginner Python project to practice functions, loops, conditionals, dictionaries, lists, user input, and program structure.