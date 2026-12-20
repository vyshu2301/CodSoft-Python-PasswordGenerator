# 🔐 Secure Password Generator | Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Project](https://img.shields.io/badge/Project-Password%20Generator-purple)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project Overview

The **Secure Password Generator** is a command-line Python application designed to generate random passwords based on user-defined length.

It uses Python's built-in `secrets` module to select random characters and provides input validation to ensure the requested password length is within the accepted range.

This project was developed as part of the **CodSoft Python Programming Internship – Task 3**.

## 🎯 Project Objectives

- Understand Python's built-in modules.
- Generate random passwords using secure random selection.
- Implement user input validation.
- Handle invalid inputs using exception handling.
- Practise loops and conditional statements.

## ✨ Key Features

- Generates random passwords dynamically.
- Supports password lengths from 8 to 128 characters.
- Includes uppercase and lowercase letters.
- Includes numeric digits and special characters.
- Validates user input.
- Handles non-numeric input gracefully.
- Uses the Python `secrets` module.

## 🛠️ Technologies & Modules

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| secrets | Secure random character selection |
| string | Provides letters, digits and symbols |

## ⚙️ Implementation Details

**1. User Input:** Accepts the desired password length.

**2. Input Validation:** Checks whether the entered length is between 8 and 128.

**3. Exception Handling:** Handles invalid non-numeric input using `try-except`.

**4. Character Selection:** Uses `secrets.choice()` to select random characters.

**5. Password Generation:** Uses a loop to construct the password.

**6. Output:** Displays the generated password.

## 📂 Project Structure

```text
Task3_PasswordGenerator/
│
├── password_generator.py
├── README.md
└── .gitignore
```

## 🚀 Installation & Execution

### Prerequisites
- Python 3.x
- Visual Studio Code or any Python-supported editor

### Steps

**1. Clone the repository**

```bash
https://github.com/vyshu2301/CodSoft-Python-PasswordGenerator.git
```

**2. Navigate to the project directory**

```bash
cd Task3_PasswordGenerator
```

**3. Execute the program**

```bash
python password_generator.py
```

**4. Enter the required password length.**

## 💻 Sample Execution

```text
===== PASSWORD GENERATOR =====

Enter password length: 12

Generated Password: [randomly generated password]

Password generated successfully!
```

## 🧪 Testing & Validation

| Test Scenario | Input | Expected Result |
|---|---|---|
| Valid input | 12 | Password generated |
| Minimum boundary | 8 | Password generated |
| Below minimum | 5 | Validation message |
| Above maximum | 150 | Validation message |
| Invalid input | hello | Error message |

All the above test scenarios were successfully verified.

## 📚 Concepts & Skills Gained

- Python programming fundamentals
- Built-in modules
- Loops and conditional statements
- Exception handling
- Input validation
- Secure random selection
- Command-line application development

## 👩‍💻 Author

**Ramana Vyshnavi**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [@vyshu2301](https://github.com/vyshu2301)

## 🏁 Conclusion

This project provided practical experience in Python programming, secure random character selection, input validation, and exception handling.

Developed as part of the **CodSoft Python Programming Internship**.