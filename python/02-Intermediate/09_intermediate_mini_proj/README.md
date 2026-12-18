# Persistent Blog Management System

Version 2.0.0

A command-line blog management application built with Python. This project expands upon my original fundamentals mini project by introducing modular architecture, persistent data storage, type hints, exception handling, and reusable business logic.

## Features

- Create, retrieve, update, and delete blog posts
- Publish and unpublish posts
- Automatic post ID generation
- Input validation and author normalization
- Automatic creation and update timestamps
- Persistent JSON data storage
- Blog statistics and interaction calculations
- Exception handling for invalid input and malformed JSON

## Technologies

- Python 3.12+
- JSON
- pathlib
- datetime
- TypedDict

The application uses the Python standard library and does not require third-party dependencies.

## Project Structure

```text
09_intermediate_mini_proj/
├── main.py
├── posts.py
├── schemas.py
├── validation.py
├── storage.py
├── stats.py
├── posts.json
└── README.md
```

| File | Responsibility |
|---|---|
| main.py | Application entry point and user interaction |
| posts.py | CRUD operations and post business logic |
| schemas.py | TypedDict data structures |
| validation.py | Input validation and normalization |
| storage.py | JSON serialization and deserialization |
| stats.py | Blog statistics and interaction calculations |
| posts.json | Automatically generated persistent data storage |

## Getting Started

Navigate to the project directory and run:

```bash
python main.py
```

On Windows, the Python launcher can also be used:

```bash
py main.py
```

The application automatically initializes an empty collection if the JSON storage file does not exist. Data is saved after successful modifications.

## Concepts Demonstrated

- Python modules and imports
- Separation of concerns
- Type hints and TypedDict
- Reusable functions
- List comprehensions
- File handling and JSON serialization
- Exception handling
- CRUD operations
- Persistent application state
- Input validation
- Modular application architecture

## Project Purpose

This project was developed as part of my transition from JavaScript and TypeScript to Python backend development.

The primary objective was to reinforce intermediate Python concepts through practical implementation and establish a foundation for object-oriented programming, relational databases, and backend API development.