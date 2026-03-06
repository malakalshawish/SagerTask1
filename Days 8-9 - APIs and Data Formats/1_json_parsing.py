"""
JSON Parsing in Python
======================
JSON (JavaScript Object Notation) is a lightweight data format commonly used for APIs.
Python's 'json' module provides methods to work with JSON data.

Key Methods:
- json.loads(): Parse JSON string to Python object
- json.dumps(): Convert Python object to JSON string
- json.load(): Read JSON from file
- json.dump(): Write JSON to file
"""

import json
from pathlib import Path

def demonstrate_json_loads():
    """Parse JSON string into Python dictionary"""
    print("=" * 60)
    print("1. Parsing JSON String (json.loads)")
    print("=" * 60)

    # JSON string (typically received from an API)
    json_string = '''
    {
        "name": "Alice Johnson",
        "age": 28,
        "email": "alice@example.com",
        "skills": ["Python", "JavaScript", "SQL"],
        "is_active": true,
        "salary": 75000.50
    }
    '''

    # Parse JSON string to Python dictionary
    #is python dictionary a python object? yes, it is a built-in data structure that can hold key-value pairs, similar to JSON objects.
    #difference between python dictionary and json object? python dictionary is a data structure in python that can hold key-value pairs, 
    #while json object is a data format that can be represented as a string. when we parse a json string using json.loads(), 
    #it converts the json object into a python dictionary, allowing us to work with the data in python.
    person = json.loads(json_string)

    print(f"Type: {type(person)}")
    print(f"Name: {person['name']}")
    print(f"Age: {person['age']}")
    print(f"Skills: {', '.join(person['skills'])}")#join list of skills into a string
    print(f"Active: {person['is_active']}")
    print()


def demonstrate_json_dumps():
    """Convert Python object to JSON string"""
    #why do we multiply by 60? to create a visual separator in the console output
    print("=" * 60)
    print("2. Converting to JSON String (json.dumps)")
    print("=" * 60)

    # Python dictionary
    employee = {
        "id": 101,
        "name": "Bob Smith",
        "department": "Engineering",
        "projects": ["API Development", "Database Design"],
        "manager": None,  # None becomes null in JSON
        "hire_date": "2024-01-15"
    }

    # Convert to JSON string (compact)
    json_compact = json.dumps(employee)
    print("Compact JSON:")
    print(json_compact)
    print()

    # Convert to JSON string (pretty printed with indentation)
    json_pretty = json.dumps(employee, indent=2)
    print("Pretty JSON:")
    print(json_pretty)
    print()

    # Convert with sorted keys
    json_sorted = json.dumps(employee, indent=2, sort_keys=True)
    print("Sorted Keys JSON:")
    print(json_sorted)
    print()


def demonstrate_json_file_operations():
    """Read from and write to JSON files"""
    print("=" * 60)
    print("3. Working with JSON Files")
    print("=" * 60)

    # Read JSON from file
    books_path = Path(__file__).parent / "sample_data" / "books.json"

    try:
        #context manager to open the file and automatically close it after reading
        with open(books_path, 'r', encoding='utf-8') as file:
            library_data = json.load(file)

        print("Library Information:")
        print(f"Name: {library_data['library']['name']}")
        print(f"Location: {library_data['library']['location']}")
        print(f"\nBooks in Library:")

        for book in library_data['library']['books']:
            availability = "Available" if book['available'] else "Checked Out"
            print(f"  - {book['title']} by {book['author']} ({book['year']}) - {availability}")
        print()

    except FileNotFoundError:
        print(f"Error: Could not find {books_path}")
        print("Make sure the sample_data/books.json file exists!")
        print()
        return

    # Write JSON to file
    output_path = Path(__file__).parent / "sample_data" / "output.json"

    new_data = {
        "processed_at": "2024-03-01T10:30:00",
        "total_books": len(library_data['library']['books']),
        "available_books": sum(1 for book in library_data['library']['books'] if book['available']),
        "book_titles": [book['title'] for book in library_data['library']['books']]
    }

    with open(output_path, 'w', encoding='utf-8') as file:
        json.dump(new_data, file, indent=2)

    print(f"Created new JSON file: {output_path}")
    print("Content:")
    print(json.dumps(new_data, indent=2))
    print()


def demonstrate_nested_json():
    """Working with nested JSON structures"""
    print("=" * 60)
    print("4. Handling Nested JSON")
    print("=" * 60)

    # Complex nested JSON (like API responses)
    #why api response? because it simulates a real-world scenario where we often receive deeply nested JSON data from APIs, 
    #and we need to know how to access and manipulate that data effectively in Python.
    #each one of these is called a key-value pair, where the key is a string (like "status", "data", "metadata") and the value
    #can be any valid JSON data type (string, number, object, array, boolean, or null).
    api_response = {
        "status": "success", 
        "data": {
            "user": {
                "id": 42,
                "username": "developer123",
                "profile": {
                    "first_name": "John",
                    "last_name": "Developer",
                    "contact": {
                        "email": "john@dev.com",
                        "phone": "+1-555-0123"
                    }
                },
                "settings": { 
                    "theme": "dark",
                    "notifications": {
                        "email": True,
                        "push": False,
                        "sms": True
                    }
                }
            },
            "posts": [
                {"id": 1, "title": "First Post", "likes": 42},
                {"id": 2, "title": "Second Post", "likes": 67}
            ]
        },
        "metadata": {
            "timestamp": "2024-03-01T10:00:00Z",
            "api_version": "v2"
        }
    }

    #difference between access and safe access? Accessing nested data directly (like api_response['data']['user']['id']) can lead to
    #a KeyError if any of the keys in the path do not exist.
    #Safe access using .get() allows you to specify a default value if the key is not found, preventing the program from 
    #crashing and providing a fallback value instead.
    
    # Accessing nested data
    print("Accessing Nested Data:")
    print(f"Status: {api_response['status']}")
    print(f"User ID: {api_response['data']['user']['id']}")
    print(f"Username: {api_response['data']['user']['username']}")
    print(f"Full Name: {api_response['data']['user']['profile']['first_name']} " + f"{api_response['data']['user']['profile']['last_name']}")
    print(f"Email: {api_response['data']['user']['profile']['contact']['email']}")
    print(f"Email Notifications: {api_response['data']['user']['settings']['notifications']['email']}")
    print()

    # Safe access with .get() to avoid KeyError
    print("Safe Access with .get():")
    theme = api_response.get('data', {}).get('user', {}).get('settings', {}).get('theme', 'default')
    print(f"Theme: {theme}")

    # This won't crash even if the key doesn't exist
    missing_key = api_response.get('data', {}).get('user', {}).get('bio', 'No bio available')
    print(f"Bio: {missing_key}")
    print()


def demonstrate_json_data_types():
    """Understanding JSON data type conversions"""
    print("=" * 60)
    print("5. JSON Data Type Conversions")
    print("=" * 60)

    # Python to JSON type mapping
    python_data = {
        "string": "Hello",
        "integer": 42,
        "float": 3.14,
        "boolean": True,
        "none_value": None,
        "list": [1, 2, 3],
        "tuple": (4, 5, 6),  # Becomes array in JSON
        "dictionary": {"nested": "value"}
    }

    json_string = json.dumps(python_data, indent=2)
    print("Python to JSON conversion:")
    print(json_string)
    print()

    # Parse back to Python
    parsed_data = json.loads(json_string)
    print("JSON to Python conversion:")
    print(f"String: {parsed_data['string']} - Type: {type(parsed_data['string'])}")
    print(f"Integer: {parsed_data['integer']} - Type: {type(parsed_data['integer'])}")
    print(f"Float: {parsed_data['float']} - Type: {type(parsed_data['float'])}")
    print(f"Boolean: {parsed_data['boolean']} - Type: {type(parsed_data['boolean'])}")
    print(f"None/Null: {parsed_data['none_value']} - Type: {type(parsed_data['none_value'])}")
    print(f"List: {parsed_data['list']} - Type: {type(parsed_data['list'])}")
    print(f"Tuple (now list): {parsed_data['tuple']} - Type: {type(parsed_data['tuple'])}")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("JSON Parsing Demonstration")
    print("=" * 60 + "\n")

    demonstrate_json_loads()
    demonstrate_json_dumps()
    demonstrate_json_file_operations()
    demonstrate_nested_json()
    demonstrate_json_data_types()

    print("=" * 60)
    print("JSON Parsing Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
