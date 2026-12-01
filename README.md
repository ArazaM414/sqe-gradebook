# SQE GradeBook

A lightweight, beginner-friendly command-line application for managing student records, recording subject marks, and calculating academic grades. Built with Python's standard library—no third-party runtime packages required.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://github.com/ArazaM414/sqe-gradebook/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- Register students with unique student IDs.
- View all students or inspect an individual record.
- Add or update marks for different subjects.
- Calculate student averages and letter grades automatically.
- View a class summary, class average, and top-performing student.
- Delete student records.
- Store records locally in a readable JSON file.
- Validate input and display helpful error messages.
- Run automated unit tests with Python's built-in `unittest`.

## Grade Scale

| Average | Grade |
| ---: | :---: |
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| Below 60 | F |

A student with no recorded marks is shown as `N/A`.

## Requirements

- Python 3.10 or newer
- Git (to clone the repository)

No external Python packages are needed to run the application.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/ArazaM414/sqe-gradebook.git
cd sqe-gradebook
```

Run the application:

```bash
python -m gradebook --help
```

## Usage

Register a student:

```bash
python -m gradebook add --id STU001 --name "Ayesha Memon"
```

Add or update a subject score:

```bash
python -m gradebook score --id STU001 --subject Mathematics --score 92
python -m gradebook score --id STU001 --subject English --score 84
```

List all students:

```bash
python -m gradebook list
```

View one student's complete record:

```bash
python -m gradebook show --id STU001
```

View class performance:

```bash
python -m gradebook report
```

Delete a student:

```bash
python -m gradebook delete --id STU001
```

By default, data is stored in `data/students.json`. Choose a different file by placing the global `--data` option before the command:

```bash
python -m gradebook --data my-data/students.json list
```

## Run Tests

Run all unit tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same test suite automatically for pushes and pull requests to `main`.

## Project Structure

```text
sqe-gradebook/
├── .github/
│   └── workflows/
│       └── tests.yml
├── gradebook/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── models.py
│   ├── service.py
│   └── storage.py
├── tests/
│   └── test_gradebook.py
├── data/                 # Created automatically when records are saved
├── LICENSE
├── README.md
└── pyproject.toml
```

## Design

The project keeps its responsibilities separate:

- **Models:** student data, input validation, averages, and grade rules.
- **Storage:** JSON loading and saving.
- **Service:** student-management operations and business rules.
- **CLI:** command parsing and user-facing output.
- **Tests:** automated checks for the model, service, and persistence.

## Contributing

See [contribute.md](contribute.md) for the contribution workflow.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
