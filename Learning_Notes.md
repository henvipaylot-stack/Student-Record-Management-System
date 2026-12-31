# Learning Notes – Functions, Files & Exception Handling

## 1. Python Functions
A function is a reusable block of code that performs a task.

```python
def greet(name):
    return "Hello " + name

print(greet("Henvi"))
```

- **Parameter:** `name` is the input variable.
- **Argument:** `"Henvi"` is the value passed to the function.
- **Return value:** `return` sends a result back to the caller.

## 2. Lambda Function
A lambda is a small anonymous function written in one line.

```python
square = lambda number: number * number
print(square(5))
```

## 3. List Comprehension
A short way to create a list from an iterable.

```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [n for n in numbers if n % 2 == 0]
print(even_numbers)
```

## 4. File Handling
The `open()` function is used to work with files. Common modes:
- `r`: read
- `w`: write (replaces old content)
- `a`: append
- `x`: create a new file

Using `with open(...)` automatically closes the file.

## 5. CSV and JSON
- **CSV:** stores data in rows and columns; useful for spreadsheet-style records.
- **JSON:** stores data in key-value format; useful for structured data.

CSV example:
```python
import csv
with open("data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name"])
    writer.writerow([1, "Asha"])
```

JSON example:
```python
import json
data = [{"id": 1, "name": "Asha"}]
with open("data.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

## 6. Virtual Environment
A virtual environment keeps project packages separate.

```bash
python -m venv venv
venv\Scripts\activate
deactivate
```

## 7. Exception Handling
Exception handling prevents a program from stopping unexpectedly.

```python
try:
    age = int(input("Enter age: "))
except ValueError:
    print("Enter a valid number.")
finally:
    print("Input process completed.")
```

- `try`: code that may cause an error.
- `except`: handles the error.
- `finally`: runs whether an error occurs or not.

## 8. Debugging
Debugging means finding and fixing errors.
1. Read the error message.
2. Check the line number.
3. Check spelling, indentation and variable names.
4. Test one feature at a time.
5. Use `print()` or the VS Code debugger.

## Project: Student Record Management System
The project performs CRUD operations:
- **Create:** Add a student.
- **Read:** View and search students.
- **Update:** Edit student information.
- **Delete:** Remove a student record.

Records are stored in CSV or JSON files. The program uses functions, lambda, list comprehension, file handling, and exception handling.
