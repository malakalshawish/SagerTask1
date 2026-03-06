"""
Quick Start - Test Your Setup
==============================
Run this script first to verify everything is working!

This script:
1. Tests that all dependencies are installed
2. Creates a test database
3. Performs basic operations
4. Confirms everything is set up correctly
"""

import sys
import sqlite3
from pathlib import Path


def check_dependencies():
    """Check if all required packages are installed"""
    print("=" * 60)
    print("Checking Dependencies")
    print("=" * 60 + "\n")

    required_packages = {
        'sqlite3': 'SQLite database (built-in)',
        'sqlalchemy': 'SQLAlchemy ORM',
        'alembic': 'Database migrations',
        'dotenv': 'Environment variables',
        'tabulate': 'Pretty table printing',
    }

    missing_packages = []

    for package, description in required_packages.items():
        try:
            if package == 'dotenv':
                import dotenv
                print(f"✅ {package:15} - {description}")
            else:
                __import__(package) # Dynamically import package to check if it's installed
                print(f"✅ {package:15} - {description}")
        except ImportError:
            print(f"❌ {package:15} - {description} (NOT FOUND)")
            missing_packages.append(package)

    print()

    if missing_packages:
        print("❌ Missing packages detected!")
        print("\nTo install missing packages, run:")
        print("  pip install -r requirements.txt")
        return False
    else:
        print("✅ All dependencies are installed!")
        return True


def test_sqlite_connection():
    """Test SQLite database connection"""
    print("\n" + "=" * 60)
    print("Testing SQLite Connection")
    print("=" * 60 + "\n")

    try:
        # Create test database
        db_path = Path("sample_databases/test.db")
        db_path.parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(str(db_path))
        print(f"✅ Connected to SQLite")
        print(f"   Database: {db_path}")
        print(f"   Python sqlite3 version: {sqlite3.version}")

        # Get SQLite version
        cursor = conn.cursor() # Create a cursor object to execute SQL commands
        cursor.execute("SELECT sqlite_version()")
        version = cursor.fetchone()[0] # Fetch the result of the query, which is a tuple, and get the first element (the version string)
        print(f"   SQLite version: {version}")

        conn.close()
        return True

    except Exception as e:
        print(f"❌ SQLite connection failed: {e}")
        return False

#difference between this function and the previous one is that this function performs actual database operations 
#(CREATE, INSERT, SELECT, UPDATE, DELETE) to verify that the database is fully functional, while the previous function
#only tests the ability to connect to the database and retrieve its version. This function ensures that you can execute SQL 
#commands and manipulate data in the database, which is essential for learning databases and ORM concepts.

#cursor is a control structure that enables traversal over the records in a database. It allows you to execute SQL commands and fetch results from the database.
#In the context of the test_sqlite_connection function, the cursor is used to execute a SQL query to retrieve the SQLite version.
#instead of using a cursor, you could also use the connection object directly to execute SQL commands, but using a cursor is a common practice as it provides 
#more flexibility and control over the execution of SQL statements and the retrieval of results.

#can thing work without a cursor? Yes, you can execute SQL commands directly on the connection object using the `execute` method, but it is generally recommended
#to use a cursor for better performance and to manage the execution of SQL statements more effectively. The cursor allows you to fetch results in a more controlled
#manner and can help with handling multiple queries and transactions.

#how does cursor provide better performance? Cursors can provide better performance because they allow you to fetch results in batches rather than retrieving all results at once.
#This can reduce memory usage and improve efficiency, especially when dealing with large datasets. Additionally, using a cursor can help manage database connections and transactions more effectively, which can further enhance performance.

def test_database_operations():
    """Test basic database operations"""
    print("\n" + "=" * 60)
    print("Testing Database Operations")
    print("=" * 60 + "\n")

    try:
        # Connect to database
        conn = sqlite3.connect("sample_databases/test.db")
        cursor = conn.cursor() # Create a cursor object to execute SQL commands
        #middleman that sends sql commands and brings back results

        # CREATE
        print("1. Testing CREATE TABLE...")
        cursor.execute("DROP TABLE IF EXISTS test_users") #tell cursor what to ask db
        cursor.execute("""
            CREATE TABLE test_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE
            )
        """)
        print("   ✅ Table created")

        # INSERT
        print("2. Testing INSERT...")
        cursor.execute(
            "INSERT INTO test_users (name, email) VALUES (?, ?)",
            ("Alice", "alice@example.com")
        )
        cursor.execute(
            "INSERT INTO test_users (name, email) VALUES (?, ?)",
            ("Bob", "bob@example.com")
        )
        conn.commit()
        print(f"   ✅ Inserted {cursor.rowcount} rows")

        # SELECT
        print("3. Testing SELECT...")
        cursor.execute("SELECT * FROM test_users")
        rows = cursor.fetchall()
        print(f"   ✅ Retrieved {len(rows)} rows")
        for row in rows:
            print(f"      - ID: {row[0]}, Name: {row[1]}, Email: {row[2]}")

        # UPDATE
        print("4. Testing UPDATE...")
        cursor.execute(
            "UPDATE test_users SET email = ? WHERE name = ?",
            ("alice.updated@example.com", "Alice")
        )
        conn.commit()
        print(f"   ✅ Updated {cursor.rowcount} row(s)")

        # DELETE
        print("5. Testing DELETE...")
        cursor.execute("DELETE FROM test_users WHERE name = ?", ("Bob",))
        conn.commit()
        print(f"   ✅ Deleted {cursor.rowcount} row(s)")

        # Verify
        cursor.execute("SELECT COUNT(*) FROM test_users")
        count = cursor.fetchone()[0]
        print(f"\n✅ Final count: {count} user(s)")

        conn.close()
        return True

    except Exception as e:
        print(f"❌ Database operations failed: {e}")
        import traceback
        traceback.print_exc()
        return False

#what is sqlalchemy? SQLAlchemy is a powerful and popular Object-Relational Mapping (ORM) library for Python that provides a high-level interface for working with databases. 
#It allows developers to interact with databases using Python objects and classes instead of writing raw SQL queries, making it easier to manage database interactions and improve code readability.
def test_sqlalchemy():
    """Test SQLAlchemy ORM"""
    print("\n" + "=" * 60)
    print("Testing SQLAlchemy ORM")
    print("=" * 60 + "\n")

    try:
        from sqlalchemy import create_engine, Column, Integer, String
        from sqlalchemy.ext.declarative import declarative_base
        from sqlalchemy.orm import sessionmaker

        print("Creating SQLAlchemy engine...")
        engine = create_engine('sqlite:///sample_databases/test_orm.db')
        print(f"✅ Engine created")
        print(f"   Dialect: {engine.dialect.name}") #The dialect is the database type (e.g., 'sqlite', 'postgresql', 'mysql') that SQLAlchemy uses to generate appropriate SQL statements for that database.
        print(f"   Driver: {engine.driver}") #The driver is the specific database adapter (e.g., 'pysqlite' for SQLite, 'psycopg2' for PostgreSQL) that SQLAlchemy uses to connect to the database. 
        #It determines how SQLAlchemy communicates with the database and executes SQL commands.
        
        #what is a database adapter? A database adapter is a software component that allows an application to communicate with a specific type of database. 
        #It provides the necessary interface and functionality to connect to the database, execute SQL commands, and retrieve results. 
        #In the context of SQLAlchemy, the driver (or database adapter) is responsible for handling the low-level communication between SQLAlchemy and the database, 
        #allowing developers to work with databases in a more abstract and Pythonic way without worrying about the underlying details of database connectivity.

        # Create base class
        #what is a base class? In the context of SQLAlchemy, a base class is a class that serves as a foundation for defining database models.
        #It is created using the `declarative_base()` function from SQLAlchemy's declarative extension. The base class provides the necessary functionality 
        #and metadata for defining tables and mapping them to Python classes. 
        #When you define a model class that inherits from the base class, SQLAlchemy uses the information from the class definition to create the corresponding 
        #database table and manage the mapping between the class attributes and the table columns. The base class is essential for using SQLAlchemy's Object-Relational Mapping (ORM) 
        #capabilities, as it allows you to define your database schema using Python classes and interact with the database in a more intuitive and object-oriented way.
        Base = declarative_base()

        # Define model
        class User(Base):
            __tablename__ = 'users'
            id = Column(Integer, primary_key=True)
            name = Column(String, nullable=False)
            email = Column(String, unique=True)

        # Create tables
        Base.metadata.create_all(engine) #The `Base.metadata.create_all(engine)` line is used to create the database tables based on the model definitions that inherit from the base class.
        #When you call `create_all()`, SQLAlchemy looks at all the classes that inherit from the base class and generates the corresponding SQL statements to create the tables in the database if they do not already exist. 
        #This is a convenient way to set up your database schema without having to write raw SQL commands for table creation. It ensures that the database structure matches the defined models in your code.
        print("✅ Tables created via ORM")

        # Create session
        Session = sessionmaker(bind=engine) #The `sessionmaker(bind=engine)` line is used to create a session factory that is bound to the database engine. A session factory is a callable that produces new Session objects when called.
        #By binding the session factory to the engine, you ensure that all sessions created from this factory will be connected to the specified database.
        session = Session()

        #whats a session object? In SQLAlchemy, a session object is an instance of the Session class that provides a workspace for interacting with the database. 
        #It manages the persistence of objects, handles transactions, and allows you to query and manipulate data in the database.
        #A session object is used to add, update, delete, and query objects in the database. It acts as a staging area for all the objects you want to work with, and it tracks changes to those objects. 
        #When you call `session.commit()`, the session will flush all pending changes to the database and commit the transaction, ensuring that your changes are saved. The session also provides methods for rolling back transactions, closing the session, and managing the lifecycle of your database interactions. It is an essential component of SQLAlchemy's ORM functionality, allowing you to work with your database in a more Pythonic and object-oriented way.

        # Add data
        user = User(name="Test User", email="test@example.com")
        session.add(user)
        session.commit()
        print("✅ Data inserted via ORM")

        # Query data
        users = session.query(User).all()
        print(f"✅ Retrieved {len(users)} user(s) via ORM")

        session.close()
        return True

    except ImportError:
        print("❌ SQLAlchemy not installed")
        return False
    except Exception as e:
        print(f"❌ SQLAlchemy test failed: {e}")
        return False


def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print("Next Steps")
    print("=" * 60 + "\n")

    print("🎉 Your setup is complete! Here's what to do next:\n")

    print("1. Read the documentation")
    print("   📖 GETTING_STARTED.md - Quick start guide")
    print("   📖 README.md - Comprehensive documentation")
    print()

    print("2. Follow the recommended learning path:")
    print("   📝 python 1_sql_basics.py          - SQL fundamentals")
    print("   📝 python 2_database_connections.py - Connect to databases")
    print("   📝 python 3_crud_operations.py     - CRUD with raw SQL")
    print("   📝 python 4_sqlalchemy_intro.py    - SQLAlchemy basics")
    print("   📝 python 5_sqlalchemy_orm.py      - ORM operations")
    print("   📝 python 6_advanced_queries.py    - Joins & aggregations")
    print("   📝 python 7_migrations.py          - Database migrations")
    print("   📝 python 8_comprehensive_example.py - Complete app")
    print()

    print("3. Set up your environment (optional):")
    print("   cp .env.example .env")
    print("   # Edit .env with your database credentials")
    print()

    print("4. Explore the sample_databases/ directory")
    print("   - Test databases created during learning")
    print("   - View with DB Browser for SQLite")
    print()

    print("📚 Documentation:")
    print("   - Each script has detailed comments")
    print("   - README.md has comprehensive explanations")
    print("   - All code follows best practices")
    print()

    print("💡 Tips:")
    print("   - Run scripts in order (1-8)")
    print("   - Read the code comments")
    print("   - Try modifying the examples")
    print("   - Practice CRUD operations")
    print()


def clean_test_databases():
    """Clean up test databases"""
    test_files = [
        "sample_databases/test.db",
        "sample_databases/test_orm.db"
    ]

    for file_path in test_files:
        path = Path(file_path)
        if path.exists():
            path.unlink()


def main():
    """Main function to run all tests"""
    print("\n" + "=" * 70)
    print("QUICK START - SETUP VERIFICATION")
    print("Day 10: Databases & ORM Basics")
    print("=" * 70 + "\n")

    # Run all tests
    results = {
        'Dependencies': check_dependencies(),
        'SQLite Connection': test_sqlite_connection(),
        'Database Operations': test_database_operations(),
        'SQLAlchemy ORM': test_sqlalchemy()
    }

    # Summary
    print("\n" + "=" * 60)
    print("Setup Summary")
    print("=" * 60 + "\n")

    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:25} {status}")
        if not passed:
            all_passed = False

    print()

    if all_passed:
        print("🎉 All tests passed! You're ready to start learning!")
        print_next_steps()

        # Clean up test databases
        clean_test_databases()

        return 0
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Check Python version (3.7+ required)")
        print("  3. Ensure write permissions for sample_databases/")
        return 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
