
# 🧮 Age Calculator | Python Project

A simple and user-friendly Age Calculator developed using Python. This project calculates a person's age from their Date of Birth (DOB) and displays the total age in different time units, including years, months, weeks, days, hours, minutes, and seconds.

---

## 📌 About the Project

The Age Calculator is a Python-based application that takes the user's date of birth as input and calculates their age using Python's `datetime` module.

It calculates age in multiple time units, counts leap years, and uses exception handling to prevent errors caused by invalid date inputs.

The project demonstrates practical implementation of Python functions, date and time calculations, conditional statements, loops, and exception handling.

---

## ✨ Features

- 🎂 Calculate total years.
- 📅 Calculate total months.
- 📆 Calculate total weeks.
- 🗓️ Calculate total days.
- ⏰ Calculate total hours.
- ⏱️ Calculate total minutes.
- ⏳ Calculate total seconds.
- 🐸 Count leap years.
- ⚠️ Handle invalid date inputs.
- 🚫 Prevent future dates from being entered.
- 🧩 Use separate functions for each calculation.
- 🔄 Calculate age using the current system date.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming Language |
| `datetime` | Date and Time Calculation |
| Functions | Code Organization |
| Exception Handling | Error Management |
| Conditional Statements | Age Calculation |
| Loops | Leap Year Calculation |
| Mathematical Operations | Time Unit Conversion |

---

## 📚 Python Module Used

```python
import datetime
```

### Module Description

- `datetime` – Used to handle dates, calculate date differences, and obtain the current system date.

---

## 📂 Project Structure

```text
Age-Calculator/
│
├── main.py
├── README.md
└── LICENSE
```

### 📄 File Description

| File | Description |
|---|---|
| `main.py` | Main Python source code containing age calculation logic |
| `README.md` | Project documentation |
| `LICENSE` | MIT License information |

---

## ⚙️ How to Run the Project

### 📋 Prerequisites

Make sure the following software is installed:

- Python 3.x
- Python interpreter
- VS Code, PyCharm, or another Python IDE.
- Git (optional).

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aasifkhancse/Age-Calculator.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd Age-Calculator
```

### 3️⃣ Run the Python File

```bash
python main.py
```

---

## 💻 Sample Input

```text
Enter DOB (DD-MM-YYYY): 11-05-2004
```

---

## 📊 Sample Output

```text
====================================
          AGE CALCULATOR
====================================

Date of Birth : 2004-05-11
Current Date  : System Current Date

------------------------------------

Total Years   : Calculated Years
Total Months  : Calculated Months
Total Weeks   : Calculated Weeks
Total Days    : Calculated Days
Total Hours   : Calculated Hours
Total Minutes : Calculated Minutes
Total Seconds : Calculated Seconds
Leap Years    : Calculated Leap Years

====================================
```

**Note:** Hours, minutes, and seconds are approximate calculations based on complete days.

---

## 🔄 Application Workflow

```text
          Start Application
                  |
                  v
             Enter DOB
                  |
                  v
          Validate Date Input
                  |
                  v
          Check Future Date
                  |
          +-------+-------+
          |               |
        Valid           Invalid
          |               |
          v               v
    Get Current Date   Show Error
          |
          v
    Calculate Age
          |
          v
   Calculate Total Months
          |
          v
    Calculate Total Weeks
          |
          v
     Calculate Total Days
          |
          v
    Calculate Total Hours
          |
          v
   Calculate Total Minutes
          |
          v
    Calculate Total Seconds
          |
          v
      Count Leap Years
          |
          v
      Display Results
          |
          v
       End Program
```

---

## 🧠 Calculation Logic

The application calculates age and converts the date difference into different time units.

### 📐 Mathematical Formulas

```text
Total Months = Total Years × 12 + Remaining Months

Total Weeks = Total Days / 7

Total Hours = Total Days × 24

Total Minutes = Total Hours × 60

Total Seconds = Total Minutes × 60
```

**Note:** The total months, weeks, days, hours, minutes, and seconds depend on the date calculation logic implemented in the program.

---

## 💡 Concepts Learned

This project demonstrates the following Python programming concepts:

| Python Concept | Implementation |
|---|---|
| Functions | Separate functions for age calculations |
| Date and Time Module | Using `datetime` |
| User Input | Taking DOB from the user |
| If-Else Statements | Date validation |
| For Loops | Leap year calculation |
| Exception Handling | Using `try-except` |
| Mathematical Operations | Time unit conversions |
| Variables | Storing date and calculation results |
| Conditional Statements | Handling valid and invalid dates |

---

## 🎯 Project Objectives

The objective of this project is to improve Python programming skills through practical implementation of:

- Python functions.
- Date and time calculations.
- User input and output.
- Conditional statements.
- Loops and iterations.
- Exception handling.
- Mathematical operations.
- Real-world problem-solving.

---

## 🔮 Future Improvements

The application can be enhanced with additional features:

- 🎨 Develop a graphical user interface (GUI).
- 📅 Add a calendar-based date picker.
- 🎂 Display the next birthday countdown.
- 📊 Display age in weeks, days, hours, and minutes dynamically.
- 🌍 Support multiple date formats.
- 💾 Save previous age calculation records.
- 📈 Generate detailed age reports.
- ⏰ Calculate age using exact current time.

---

## 👨‍💻 Author

**Aasif Khan**

- GitHub Profile: [@aasifkhancse](https://github.com/aasifkhancse)
- Project Repository: [Age Calculator](https://github.com/aasifkhancse/Age-Calculator)

---

## 📜 License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star on GitHub.

Your support is appreciated!

**Thank you for visiting my repository!** 🧮
