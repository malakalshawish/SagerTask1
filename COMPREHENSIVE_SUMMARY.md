# Python Backend Development - Comprehensive Summary

This document summarizes all the important concepts covered in Task1 - Python, with enough detail to discuss them confidently.

---

## Table of Contents
1. [Core Python Fundamentals](#1-core-python-fundamentals)
2. [Data Structures & Functions](#2-data-structures--functions)
3. [File Handling & Error Management](#3-file-handling--error-management)
4. [Modules, Packages & Virtual Environments](#4-modules-packages--virtual-environments)
5. [APIs & Data Formats](#5-apis--data-formats)
6. [Databases & ORM](#6-databases--orm)
7. [Asynchronous Programming & Integration Patterns](#7-asynchronous-programming--integration-patterns)
8. [Practical Project: Weather Tracker](#8-practical-project-weather-tracker)

---

## 1. Core Python Fundamentals

### Data Types
**Numeric Types:**
- `int`: Whole numbers (positive/negative)
- `float`: Decimal numbers
- `complex`: Numbers with real and imaginary parts

**Sequence Types:**
- `str`: Immutable sequence of characters
- `list`: Mutable ordered collection `[1, 2, 3]`
- `tuple`: Immutable ordered collection `(1, 2, 3)`

**Other Types:**
- `bool`: True/False values
- `set`: Unordered collection of unique items `{1, 2, 3}`
- `dict`: Key-value pairs `{"name": "Alice", "age": 25}`

### Operators
- **Arithmetic**: `+`, `-`, `*`, `/`, `//` (floor division), `%` (modulus), `**` (exponentiation)
- **Comparison**: `==`, `!=`, `>`, `<`, `>=`, `<=`
- **Logical**: `and`, `or`, `not`
- **Assignment**: `=`, `+=`, `-=`, `*=`, etc.

### Control Flow
**Conditionals:**
```python
if condition:
    # code
elif another_condition:
    # code
else:
    # code
```

**Loops:**
```python
# For loop - iterate over sequences
for item in sequence:
    # code

# While loop - repeat while condition is true
while condition:
    # code

# Loop controls
break      # Exit loop immediately
continue   # Skip to next iteration
```

### Input/Output
- `input()`: Get user input (returns string)
- `print()`: Display output
- **f-strings**: Embed expressions in strings `f"Hello {name}"`

---

## 2. Data Structures & Functions

### Functions
```python
def function_name(param1, param2="default"):
    """Docstring describing the function"""
    # function body
    return result
```

**Key Concepts:**
- **Parameters vs Arguments**: Parameters are in definition, arguments are actual values passed
- **Default Parameters**: Provide default values for optional parameters
- **Return Values**: Use `return` to send data back to caller
- **Scope**: Local variables exist only within the function

### Advanced Data Structures
**Lists:**
- Mutable, ordered, allow duplicates
- Methods: `append()`, `extend()`, `insert()`, `remove()`, `pop()`
- List comprehensions: `[x*2 for x in range(10)]`

**Dictionaries:**
- Key-value pairs, keys must be unique
- Methods: `get()`, `keys()`, `values()`, `items()`
- Dictionary comprehensions: `{k: v for k, v in items}`

**Sets:**
- Unordered, unique elements
- Operations: `union()`, `intersection()`, `difference()`

---

## 3. File Handling & Error Management

### File Operations
```python
# Reading files
with open('file.txt', 'r') as file:
    content = file.read()

# Writing files
with open('file.txt', 'w') as file:
    file.write('content')

# Appending
with open('file.txt', 'a') as file:
    file.write('more content')
```

**Why use `with` statement?**
- Automatically closes the file even if an error occurs
- Context manager ensures proper resource cleanup
- Best practice for file operations

### Working with CSV
```python
import csv

# Reading CSV
with open('data.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row['column_name'])

# Writing CSV
with open('output.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=['name', 'age'])
    writer.writeheader()
    writer.writerow({'name': 'Alice', 'age': 25})
```

### Error Handling
```python
try:
    # Code that might raise an exception
    result = risky_operation()
except SpecificError as e:
    # Handle specific error
    print(f"Error: {e}")
except AnotherError:
    # Handle different error
    pass
else:
    # Runs if no exception occurred
    print("Success!")
finally:
    # Always runs (cleanup code)
    cleanup()
```

**Common Exceptions:**
- `FileNotFoundError`: File doesn't exist
- `ValueError`: Invalid value
- `TypeError`: Wrong type
- `KeyError`: Dictionary key doesn't exist
- `IndexError`: List index out of range

---

## 4. Modules, Packages & Virtual Environments

### Modules
**What is a module?**
- A Python file (`.py`) containing functions, classes, and variables
- Promotes code reusability and organization

```python
# my_module.py
def greet(name):
    return f"Hello {name}"

# main.py
import my_module
print(my_module.greet("Alice"))

# Or import specific items
from my_module import greet
print(greet("Bob"))
```

### Packages
**What is a package?**
- A directory containing multiple modules
- Must have `__init__.py` file (can be empty)
- Organizes related modules into a hierarchy

```
my_package/
├── __init__.py
├── module1.py
└── module2.py
```

### Virtual Environments
**Why use virtual environments?**
- Isolate project dependencies
- Different projects can use different package versions
- Avoid conflicts between project requirements

```bash
# Create virtual environment
python -m venv venv_name

# Activate (macOS/Linux)
source venv_name/bin/activate

# Activate (Windows)
venv_name\Scripts\activate

# Install packages
pip install package_name

# Save dependencies
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt
```

---

## 5. APIs & Data Formats

### JSON (JavaScript Object Notation)
**What is JSON?**
- Lightweight data format for data exchange
- Human-readable text format
- Commonly used in APIs

```python
import json

# Parse JSON string to Python object
json_string = '{"name": "Alice", "age": 25}'
data = json.loads(json_string)  # Returns dict

# Convert Python object to JSON string
person = {"name": "Bob", "age": 30}
json_string = json.dumps(person, indent=2)

# Read from file
with open('data.json', 'r') as file:
    data = json.load(file)

# Write to file
with open('output.json', 'w') as file:
    json.dump(data, file, indent=2)
```

**JSON Data Types:**
- String, Number, Boolean, null
- Array (→ Python list)
- Object (→ Python dict)

### HTTP & APIs
**HTTP Methods:**
- `GET`: Retrieve data
- `POST`: Create new resource
- `PUT`: Update entire resource
- `PATCH`: Update part of resource
- `DELETE`: Remove resource

**Status Codes:**
- **2xx Success**: 200 OK, 201 Created
- **3xx Redirection**: 301 Moved Permanently, 302 Found
- **4xx Client Error**: 400 Bad Request, 401 Unauthorized, 404 Not Found
- **5xx Server Error**: 500 Internal Server Error, 503 Service Unavailable

### Making API Requests
```python
import requests

# GET request
response = requests.get('https://api.example.com/users')
if response.status_code == 200:
    data = response.json()

# POST request
payload = {'name': 'Alice', 'email': 'alice@example.com'}
response = requests.post('https://api.example.com/users', json=payload)

# Query parameters
params = {'page': 1, 'limit': 10}
response = requests.get('https://api.example.com/users', params=params)

# Headers (authentication)
headers = {'Authorization': 'Bearer YOUR_TOKEN'}
response = requests.get('https://api.example.com/data', headers=headers)
```

### Error Handling for APIs
```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raises HTTPError for bad status
    data = response.json()
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection failed")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

### Environment Variables
**Why use environment variables?**
- Keep secrets (API keys, passwords) out of code
- Different configurations for different environments (dev, prod)
- Security best practice

```python
import os
from dotenv import load_dotenv

# Load from .env file
load_dotenv()

# Access environment variable
api_key = os.getenv('API_KEY')
db_url = os.getenv('DATABASE_URL', 'default_value')
```

**.env file:**
```
API_KEY=your_secret_key_here
DATABASE_URL=postgresql://localhost/mydb
DEBUG=True
```

**Important:** Never commit `.env` files to version control!

---

## 6. Databases & ORM

### SQL Basics
**What is SQL?**
- Structured Query Language for managing relational databases
- Tables with rows and columns
- Relationships between tables

**CRUD Operations:**
```sql
-- CREATE
INSERT INTO users (name, email) VALUES ('Alice', 'alice@example.com');

-- READ
SELECT * FROM users WHERE age > 25;

-- UPDATE
UPDATE users SET email = 'newemail@example.com' WHERE id = 1;

-- DELETE
DELETE FROM users WHERE id = 1;
```

### SQLite with Python
```python
import sqlite3

# Connect to database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Execute SQL
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE
    )
''')

# Insert data (using placeholders to prevent SQL injection)
cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",
               ("Alice", "alice@example.com"))
conn.commit()

# Query data
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

# Close connection
conn.close()
```

**What is a cursor?**
- A control structure that enables traversal over database records
- Middleman that sends SQL commands and brings back results
- Allows fetching results in batches for better performance

### SQLAlchemy ORM
**What is ORM (Object-Relational Mapping)?**
- Maps Python classes to database tables
- Python objects represent database rows
- Write Python code instead of SQL
- Database-agnostic (works with PostgreSQL, MySQL, SQLite, etc.)

**Benefits:**
- Type safety and IDE autocomplete
- Prevents SQL injection automatically
- Easier to maintain and refactor
- Database-independent code

**Core Components:**
1. **Engine**: Connects to the database
2. **Base**: Foundation for defining models
3. **Session**: Manages database transactions
4. **Models**: Python classes representing tables

```python
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Create base class
Base = declarative_base()

# Define model (maps to database table)
class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self): #what happens without this line? 
        return f"<User(id={self.id}, name='{self.name}')>"

# Create engine and tables
engine = create_engine('sqlite:///database.db')
Base.metadata.create_all(engine)

# Create session factory
Session = sessionmaker(bind=engine)
session = Session()

# Create (INSERT)
new_user = User(name="Alice", email="alice@example.com")
session.add(new_user)
session.commit()

# Read (SELECT)
users = session.query(User).all()
user = session.query(User).filter_by(name="Alice").first()

# Update
user.email = "newemail@example.com"
session.commit()

# Delete
session.delete(user)
session.commit()

# Close session
session.close()
```

**Key Differences: Raw SQL vs ORM:**

| Raw SQL           | SQLAlchemy ORM |
|------------------ | ----------------|
| Write SQL strings | Write Python code |
| Returns tuples    | Returns Python objects |
| Manual type conversion | Automatic type handling |
| Database-specific | Database-agnostic |
| SQL injection risk | Protected automatically |

**Session Object:**
- Workspace for interacting with the database
- Manages persistence of objects
- Tracks changes to objects
- `session.add()`: Stage object for insertion
- `session.commit()`: Save changes to database
- `session.rollback()`: Undo uncommitted changes

---

## 7. Asynchronous Programming & Integration Patterns

### What is Asynchronous Programming?
**Synchronous (Traditional):**
- Tasks run one after another
- Each task blocks until complete
- 3 tasks taking 1 second each = 3 seconds total

**Asynchronous (Concurrent):**
- Tasks can run concurrently
- While waiting (I/O, network), other tasks can run
- 3 tasks taking 1 second each = ~1 second total (if concurrent)

### Asyncio Basics
```python
import asyncio

# Define async function (coroutine)
async def fetch_data(url):
    print(f"Fetching {url}...")
    await asyncio.sleep(1)  # Simulates I/O operation
    return f"Data from {url}"

# Run single coroutine
result = asyncio.run(fetch_data("http://example.com"))

# Run multiple coroutines concurrently
async def main():
    results = await asyncio.gather(
        fetch_data("http://site1.com"),
        fetch_data("http://site2.com"),
        fetch_data("http://site3.com")
    )
    return results

results = asyncio.run(main())
```

**Key Concepts:**
- `async def`: Defines a coroutine (async function)
- `await`: Pauses execution until result is ready (yields control)
- `asyncio.gather()`: Runs multiple coroutines concurrently
- `asyncio.run()`: Runs the main async function

**When to Use Async:**
- I/O-bound operations (API calls, file I/O, database queries)
- Multiple independent tasks
- Need to handle many concurrent connections

**When NOT to Use Async:**
- CPU-bound operations (heavy calculations)
- Simple sequential tasks
- When blocking libraries must be used

### Async HTTP Requests
```python
import aiohttp
import asyncio

async def fetch_weather(city):
    async with aiohttp.ClientSession() as session:
        async with session.get(f"http://api.weather.com/{city}") as response:
            return await response.json()

async def fetch_multiple_cities():
    results = await asyncio.gather(
        fetch_weather("London"),
        fetch_weather("Paris"),
        fetch_weather("Tokyo")
    )
    return results

# Much faster than sequential requests!
asyncio.run(fetch_multiple_cities())
```

---

## 8. Practical Project: Weather Tracker

### Project Architecture
Built a complete data pipeline with modular architecture:

```
WeatherTracker/
├── config.py       - Configuration & environment variables
├── models.py       - Database models (SQLAlchemy ORM)
├── api_client.py   - API integration
├── utils.py        - Data transformation
├── main.py         - Orchestration
├── view_data.py    - Query & display data
└── export_to_json.py - Export to JSON
```

### Key Concepts Applied

**1. Separation of Concerns**
- Each module has a single, well-defined responsibility
- Changes in one module don't affect others
- Easier to test and maintain

**2. Configuration Management**
```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
CITIES = ["Amman", "Dubai"]
```

**3. Data Transformation Pipeline**
```
Raw API Response → Transform → Clean Data → Database
```

**Why Transform?**
- API response is nested and messy: `{"main": {"temp": 18.5}}`
- Database expects flat structure: `{"temperature": 18.5}`
- Transformation layer bridges the gap

**4. Error Handling**
```python
try:
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    return None
```

**5. Database Integration**
- Used SQLAlchemy ORM for database operations
- Defined models matching data structure
- Automatic type conversion (datetime, float, string)

**6. Data Flow**
```
1. main.py orchestrates the process
2. config.py provides settings and API key
3. api_client.py fetches data from weather API
4. utils.py transforms messy API response to clean dict
5. models.py defines database schema
6. Data stored in SQLite database
7. view_data.py queries and displays data
8. export_to_json.py converts database records to JSON
```

### Important Distinctions

**Python float vs SQLAlchemy Float:**
- `float`: Python's built-in type for decimal numbers (in memory)
- `Float`: SQLAlchemy's column type (tells database to create FLOAT column)
- SQLAlchemy translates `Float` to database-specific type (REAL in SQLite, DOUBLE in MySQL)

**Why Use utils.py for Export?**
- SQLAlchemy objects can't be directly converted to JSON
- `datetime` objects aren't JSON-serializable
- `utils.record_to_dict()` extracts just the data fields
- Converts `datetime` to string using `.isoformat()`

**Database Files:**
- SQLite stores data in binary format (not human-readable)
- Can't view with text editor
- Need to query with Python or use SQLite browser tool

---

## Key Takeaways

### Best Practices Learned

1. **Always Use Environment Variables for Secrets**
   - Never hardcode API keys
   - Use `.env` files and `python-dotenv`
   - Add `.env` to `.gitignore`

2. **Error Handling is Essential**
   - Always handle potential errors (network, file I/O, API)
   - Use specific exception types
   - Provide helpful error messages

3. **Modular Code is Maintainable Code**
   - Separate concerns into different modules
   - Each function/module should do one thing well
   - Makes testing and debugging easier

4. **Use Context Managers for Resources**
   - `with open()` for files
   - `with session` for database connections
   - Automatic cleanup even if errors occur

5. **Type Hints Improve Code Quality**
   - `def function(name: str) -> str:`
   - Better IDE support and autocomplete
   - Self-documenting code

6. **ORM vs Raw SQL**
   - ORM for complex applications (type safety, relationships)
   - Raw SQL for simple queries or performance-critical code
   - Know both approaches

7. **Async for I/O-Bound Operations**
   - Makes concurrent API calls much faster
   - Don't use for CPU-bound work
   - Requires async libraries (aiohttp, not requests)

### Common Patterns

**Configuration Pattern:**
```python
# Load config once, use everywhere
from config import API_KEY, BASE_URL

def fetch_data():
    return requests.get(BASE_URL, params={'key': API_KEY})
```

**Data Transformation Pattern:**
```python
# Separate data fetching from transformation
def fetch_data() -> dict:
    return api_client.fetch()

def transform_data(raw: dict) -> dict:
    return {'clean_field': raw['nested']['field']}

def save_data(clean: dict):
    db.save(clean)
```

**Error Handling Pattern:**
```python
def safe_operation():
    try:
        return risky_operation()
    except SpecificError as e:
        log_error(e)
        return default_value
    finally:
        cleanup()
```

---

## Discussion Points

### API Integration
- **Question**: Why use environment variables for API keys?
- **Answer**: Security - keeps secrets out of code/version control. Different keys for dev/prod environments.

### Databases
- **Question**: When should you use ORM vs raw SQL?
- **Answer**: ORM for complex apps with relationships, type safety. Raw SQL for simple queries or when you need maximum performance.

### Async Programming
- **Question**: Why is async faster for API calls?
- **Answer**: While waiting for one API response, async can start other requests. Sequential would wait for each to finish before starting the next.

### Data Transformation
- **Question**: Why not store the raw API response directly in the database?
- **Answer**: Raw responses are nested and messy. Transformation creates clean, flat data that matches your database schema and is easier to query.

### File vs Database Storage
- **Question**: When to use JSON files vs databases?
- **Answer**: JSON files for simple data, backups, sharing between systems. Databases for querying, relationships, concurrent access, data integrity.

---

## Next Steps

To solidify these concepts:
1. Build similar projects with different APIs (GitHub, weather, cryptocurrency)
2. Add more features (data visualization, scheduled runs, multiple data sources)
3. Learn PostgreSQL or MySQL (production databases)
4. Explore FastAPI or Flask for building REST APIs
5. Learn about database migrations (Alembic)
6. Practice async programming with real-world scenarios

---

**Remember:** The best way to learn is by building. Take these concepts and apply them to projects that interest you!
