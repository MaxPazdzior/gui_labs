# gui_labs

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-SQL-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-Data-000000?style=for-the-badge&logo=json&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

Exercises, homework and course material from the **GUI / Python** course of my vocational retraining (German: *Umschulung*) as an **IT Specialist for Application Development** (*Fachinformatiker für Anwendungsentwicklung*, FIAE).

This repository documents my learning progress: my own homework solutions, the example code shown in class, and the reference solutions provided by the instructor.

> **Note:** The tasks were set in German, so code comments, variable names and console output are mostly in German. The repository structure and documentation are in English.

---

## Languages & Technologies

| Language / Tool | Used for |
|---|---|
| **Python 3.13** | All programs and exercises |
| **SQL (SQLite)** | Storing and querying data via Python's built-in `sqlite3` module |
| **JSON** | Input / test data files read with Python's `json` module |

Topics covered so far:

- Functions, loops and input validation (`try` / `except`)
- Reading and processing JSON files
- SQLite databases: `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE` (CRUD)
- Parameterized SQL queries
- Error handling with `try` / `except` / `finally`
- Modular programming with Python packages (`__init__.py`, imports)
- Decorators

---

## Repository Structure

```
gui_labs/
├── python/
│   ├── homework/                 # My own homework solutions
│   │   ├── bloodalcohol/         # Blood alcohol calculator (Widmark formula)
│   │   ├── christmastree/        # Christmas tree data from a JSON file
│   │   └── sql/                  # Server management with SQLite
│   │       └── sql_module/       # The same program split into modules
│   ├── professor_examples/       # Example code shown in class
│   └── professor_solutions/      # Reference solutions from the instructor
├── .gitignore
├── LICENSE
└── README.md
```

---

## Homework

### Blood Alcohol Calculator — `python/homework/bloodalcohol/`

Estimates the blood alcohol concentration using the **Widmark formula**:

```
c = A / (m * r)      with      A = V * ε * ρ
```

| Symbol | Meaning |
|---|---|
| `c` | Blood alcohol concentration in g/kg (‰) |
| `A` | Mass of alcohol consumed in g |
| `m` | Body mass in kg |
| `r` | Distribution factor (men ≈ 0.7, women ≈ 0.6) |
| `V` | Volume of the drink in ml |
| `ε` | Alcohol by volume (beer 0.05, wine 0.12, scotch 0.46) |
| `ρ` | Density of alcohol (0.8 g/ml) |

The program offers two modes:

1. Calculate all records from `testdaten.json`
2. Enter gender, weight, volume and drink manually (with input validation)

### Christmas Tree — `python/homework/christmastree/`

Reads the height and width of several Christmas trees from `Weihnachtsbaum.json` and logs the number of trees found to the console.

### Server Management (SQL) — `python/homework/sql/`

A small console application that manages servers in an **SQLite** database (`server.db`). Each server has a name, IP address, operating system, status and location.

Menu functions:

| Function | Description |
|---|---|
| `create_server()` | Add a new server |
| `list_server()` | Show all servers |
| `find_server_by_name()` | Look up a server by name |
| `delete_server()` | Delete a server |
| `update_server()` | Edit a field of an existing server |

There are two versions:

- `07.12.2026_sql_homework.py` — everything in a single file
- `09.12.2026_modular_programming_homework.py` — the same program, with each function moved into its own module inside the `sql_module` package

---

## Professor Examples — `python/professor_examples/`

Code demonstrated during class:

- **Decorators** — `demo_decorator_1.py` to `demo_decorator_5.py`: functions as objects, wrapping functions, the `@` syntax
- **SQLite** — `sql_create_data.py` (create & fill a table), `sql_add_data.py` (add data), `sql_read_database.py` (read data)

## Professor Solutions — `python/professor_solutions/`

- `bloodalcohol_solution.py` — the instructor's reference solution for the blood alcohol task, for comparison with my own solution

---

## Getting Started

**Requirements:** Python 3.10 or newer. No external packages are needed — only the standard library (`json`, `sqlite3`).

```bash
git clone <repository-url>
cd gui_labs
python python/homework/bloodalcohol/04.12.2026_bloodalcohol_homework.py
```

> **Heads-up:** Some scripts still use the file paths from the original course folder (e.g. `GUI/Python/...`). If a script cannot find its JSON or database file, adjust the path at the top of the script to match where you run it from.

---

## License

This project is licensed under the [MIT License](LICENSE).
