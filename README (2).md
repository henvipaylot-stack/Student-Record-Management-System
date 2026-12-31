# Student Record Management System

A beginner-friendly Python console project for the **Functions, Files & Exception Handling** task.

## Features
- Add student
- View all students
- Search by ID or name
- Update student details
- Delete student with confirmation
- Save records in CSV or JSON format
- Input validation and exception handling

## Requirements
- Python 3.8 or later
- No external packages required

## Run the project
1. Extract the ZIP file.
2. Open the folder in VS Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

5. Choose `1` for CSV or `2` for JSON.
6. Use the menu to manage student records.

## Virtual environment (optional but useful)
Create:
```bash
python -m venv venv
```
Activate on Windows:
```bash
venv\Scripts\activate
```
Run:
```bash
python main.py
```
Deactivate:
```bash
deactivate
```

## Files created automatically
- `students.csv` when CSV is selected
- `students.json` when JSON is selected

These files are created in the same folder as `main.py` when you save records.

## Concepts demonstrated
- Functions and parameters: `add_student(records)`, `save_records(records, storage)`
- Return values: `load_records()` returns a list; `save_records()` returns success/failure
- Lambda: sorting records by student name
- List comprehension: searching and counting records
- File handling: `open()`, `with`, reading and writing
- CSV: `csv.DictReader`, `csv.DictWriter`
- JSON: `json.load`, `json.dump`
- Exception handling: `try`, `except`, and `KeyboardInterrupt`
