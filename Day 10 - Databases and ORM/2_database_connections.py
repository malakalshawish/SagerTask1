"""
Database Connections in Python
===============================
Learn how to connect to different databases:
- SQLite (sqlite3) - Built-in, file-based
- PostgreSQL (psycopg2) - Popular production database

Covers:
- Connection strings
- Connection pooling
- Context managers
- Error handling
"""

import sqlite3
from pathlib import Path
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def demonstrate_sqlite_connection():
    """
    SQLite connections - Simple and built-in
    """
    print("=" * 60)
    print("1. SQLite Connections")
    print("=" * 60)

    print("\nWhat is SQLite?")
    print("- Built into Python (no installation needed)")
    print("- File-based database (single .db file)")
    print("- Perfect for development and small apps")
    print("- Full SQL support")
    print("- No server required")
    print()

    print("--- Example 1: Basic Connection ---\n")

    # Create connection
    db_path = "sample_databases/demo.db"
    print(f"Connecting to: {db_path}")

    conn = sqlite3.connect(db_path)
    print("✅ Connected to SQLite database!")
    print(f"   Database: {db_path}")
    print(f"   SQLite version: {sqlite3.version}")
    print()

    # Test connection
    cursor = conn.cursor()
    cursor.execute("SELECT sqlite_version()")
    version = cursor.fetchone()[0]
    print(f"   Database version: {version}")

    conn.close()
    print("✅ Connection closed")
    print()

    print("--- Example 2: In-Memory Database ---\n")

    print("Perfect for testing - data disappears when connection closes")
    conn = sqlite3.connect(':memory:')
    print("✅ Connected to in-memory database")

    # Create and use table
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE test (id INTEGER, name TEXT)")
    cursor.execute("INSERT INTO test VALUES (1, 'Test')")
    cursor.execute("SELECT * FROM test")
    print(f"   Data: {cursor.fetchall()}")

    conn.close()
    print("✅ Connection closed (data is now gone)")
    print()

    print("--- Example 3: Connection with Options ---\n")

    conn = sqlite3.connect(
        "sample_databases/demo.db",
        timeout=10.0,           # Wait 10 seconds if database is locked
        isolation_level=None,   # Auto-commit mode
        check_same_thread=False # Allow multi-threading (use with caution)
    )
    print("✅ Connected with custom options")
    print("   timeout=10.0         - Wait time for locked database")
    print("   isolation_level=None - Auto-commit mode")
    print()

    conn.close()

    print("--- Example 4: Using Context Manager ---\n")

    print("Automatically handles connection cleanup:")
    print("```python")
    print("with sqlite3.connect('database.db') as conn:")
    print("    cursor = conn.cursor()")
    print("    # Do work...")
    print("    # Automatically commits and closes")
    print("```")
    print()

    with sqlite3.connect("sample_databases/demo.db") as conn:
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")
        cursor.execute("INSERT INTO users VALUES (1, 'Alice')")
        print("✅ Operations completed (auto-committed)")

    print("✅ Connection closed automatically")
    print()


def demonstrate_row_factory():
    """
    Row factory - Get results as dictionaries instead of tuples
    """
    #example: By default, sqlite3 returns query results as tuples, which can be accessed by index (e.g., row[0], row[1]).
    #Using a row factory allows you to get results as dictionary-like objects, where you can access columns by name
    #(e.g., row['id'], row['name']), making the code more readable and easier to maintain.
    print("=" * 60)
    print("2. Row Factory - Better Result Format")
    print("=" * 60)

    print("\n--- Default Behavior (Tuples) ---\n")

    conn = sqlite3.connect("sample_databases/demo.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM users")
    rows = cursor.fetchall()

    print("Results as tuples:")
    for row in rows:
        print(f"  {row}")  # (1, 'Alice')
        print(f"  Access by index: row[0]={row[0]}, row[1]={row[1]}")
    print()

    conn.close()

    print("--- Using Row Factory (Dictionary-like) ---\n")

    conn = sqlite3.connect("sample_databases/demo.db")
    conn.row_factory = sqlite3.Row  # Enable Row factory
    cursor = conn.cursor()

    cursor.execute("SELECT id, name FROM users")
    rows = cursor.fetchall()

    print("Results as Row objects (dictionary-like):")
    for row in rows:
        print(f"  ID: {row['id']}, Name: {row['name']}")
        print(f"  Can also use index: row[0]={row[0]}")
    print()

    conn.close()
    print("✅ Much more readable!")
    print()


def demonstrate_connection_class():
    """
    Creating a connection manager class
    """
    print("=" * 60)
    print("3. Connection Manager Class")
    print("=" * 60)

    print("\nBest Practice: Create a reusable connection manager\n")

    class DatabaseConnection:
        """
        Reusable database connection manager
        """

        #the difference between __enter__ and __exit__ is that __enter__ is called when 
        #the context manager is entered (e.g., at the start of a with block) and is responsible for setting up the resource 
        #(in this case, establishing a database connection) and returning it.
        #On the other hand, __exit__ is called when the context manager is exited (e.g., at the end of a with block) 
        #and is responsible for cleaning up the resource (in this case, closing the database connection).
        #It also handles any exceptions that may occur within the block, allowing for proper error handling and resource management.

        def __init__(self, db_path: str):
            self.db_path = db_path
            self.conn: Optional[sqlite3.Connection] = None

        def __enter__(self):
            """Context manager entry"""
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
            return self.conn

        def __exit__(self, exc_type, exc_val, exc_tb):
            """Context manager exit"""
            if exc_type is not None:
                # Error occurred, rollback
                self.conn.rollback()
            else:
                # No error, commit
                self.conn.commit()
            self.conn.close()

    print("Usage:")
    print("```python")
    print("with DatabaseConnection('database.db') as conn:")
    print("    cursor = conn.cursor()")
    print("    cursor.execute('SELECT * FROM users')")
    print("    # Auto-commits on success, rolls back on error")
    print("```")
    print()

    # Use it
    with DatabaseConnection("sample_databases/demo.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM users")
        result = cursor.fetchone()
        print(f"✅ Found {result['count']} users")
    print("✅ Connection handled automatically")
    print()


def demonstrate_postgresql_connection():
    """
    PostgreSQL connections (demonstration - requires psycopg2)
    """
    print("=" * 60)
    print("4. PostgreSQL Connections")
    print("=" * 60)

    print("\nWhat is PostgreSQL?")
    print("- Professional-grade database")
    print("- Used in production environments")
    print("- Client-server architecture")
    print("- Advanced features (JSON, arrays, etc.)")
    print()

    print("--- Installation ---\n")
    print("Install the psycopg2 driver:")
    print("  pip install psycopg2-binary")
    print()

    print("--- Connection String Format ---\n")
    print("host       - Server address (e.g., localhost)")
    print("port       - Port number (default: 5432)")
    print("database   - Database name")
    print("user       - Username")
    print("password   - Password")
    print()

    print("--- Example 1: Basic Connection (Code) ---\n")

    print("```python")
    print("import psycopg2")
    print()
    print("# Connect to PostgreSQL")
    print("conn = psycopg2.connect(")
    print("    host='localhost',")
    print("    port=5432,") #default port for PostgreSQL
    print("    database='myapp',")
    print("    user='myuser',")
    print("    password='mypassword'")
    print(")")
    print()
    print("# Use connection")
    print("cursor = conn.cursor()")
    print("cursor.execute('SELECT version()')")
    print("version = cursor.fetchone()[0]")
    print("print(f'PostgreSQL version: {version}')")
    print()
    print("conn.close()")
    print("```")
    print()

    print("--- Example 2: Connection from Environment Variables ---\n")

    print("```python")
    print("import os")
    print("import psycopg2")
    print("from dotenv import load_dotenv")
    print()
    print("load_dotenv()")
    print()
    print("conn = psycopg2.connect(")
    print("    host=os.getenv('POSTGRES_HOST'),")
    print("    port=os.getenv('POSTGRES_PORT'),")
    print("    database=os.getenv('POSTGRES_DB'),")
    print("    user=os.getenv('POSTGRES_USER'),")
    print("    password=os.getenv('POSTGRES_PASSWORD')")
    print(")")
    print("```")
    print()

    print("--- Example 3: Connection URL ---\n")

    print("Alternative format - single string:")
    print("```python")
    print("DATABASE_URL = 'postgresql://user:password@localhost:5432/myapp'")
    print("conn = psycopg2.connect(DATABASE_URL)")
    print("```")
    print()

    print("--- Example 4: Connection with Context Manager ---\n")

    print("```python")
    print("with psycopg2.connect(DATABASE_URL) as conn:")
    print("    with conn.cursor() as cursor:")
    print("        cursor.execute('SELECT * FROM users')")
    print("        users = cursor.fetchall()")
    print("        print(f'Found {len(users)} users')")
    print("# Auto-commits and closes")
    print("```")
    print()

    # Try to actually connect if psycopg2 is installed
    try:
        import psycopg2

        print("✅ psycopg2 is installed!")
        print()

        # Get credentials from environment
        host = os.getenv('POSTGRES_HOST', 'localhost')
        port = os.getenv('POSTGRES_PORT', '5432')
        database = os.getenv('POSTGRES_DB')
        user = os.getenv('POSTGRES_USER')
        password = os.getenv('POSTGRES_PASSWORD')

        if all([database, user, password]):
            print("Attempting to connect to PostgreSQL...")
            try:
                conn = psycopg2.connect(
                    host=host,
                    port=port,
                    database=database,
                    user=user,
                    password=password
                )
                print("✅ Connected to PostgreSQL!")

                cursor = conn.cursor()
                cursor.execute('SELECT version()')
                version = cursor.fetchone()[0]
                print(f"   Version: {version[:50]}...")

                conn.close()
            except psycopg2.OperationalError as e:
                print(f"❌ Connection failed: {e}")
                print("   (This is expected if PostgreSQL is not installed/configured)")
        else:
            print("ℹ️  PostgreSQL credentials not configured in .env file")
            print("   Copy .env.example to .env and add your credentials")
        print()

    except ImportError:
        print("ℹ️  psycopg2 not installed (optional)")
        print("   Install with: pip install psycopg2-binary")
        print()


def demonstrate_error_handling():
    """
    Proper error handling for database connections
    """
    print("=" * 60)
    print("5. Connection Error Handling")
    print("=" * 60)

    print("\n--- Example 1: Try/Except/Finally Pattern ---\n")

    print("```python")
    print("def safe_database_operation():")
    print("    conn = None")
    print("    try:")
    print("        conn = sqlite3.connect('database.db')")
    print("        cursor = conn.cursor()")
    print("        cursor.execute('SELECT * FROM users')")
    print("        conn.commit()")
    print("        return cursor.fetchall()")
    print("    except sqlite3.Error as e:")
    print("        print(f'Database error: {e}')")
    print("        if conn:")
    print("            conn.rollback()")
    print("    finally:")
    print("        if conn:")
    print("            conn.close()")
    print("```")
    print()

    print("--- Example 2: Common SQLite Errors ---\n")

    # Error 1: Database locked
    #locking occurs when one connection is writing to the database and another connection tries to access it. 
    #This can lead to an OperationalError with the message "database is locked". To mitigate this, you can increase the timeout value when connecting 
    #to the database, allowing the second connection to wait for a specified amount of time before giving up. Additionally, using Write-Ahead Logging (WAL) mode can help reduce locking issues by allowing multiple readers and a single writer to access the database simultaneously.
    print("1. sqlite3.OperationalError - Database is locked")
    print("   Solution: Increase timeout, use WAL mode") #WAL (Write-Ahead Logging) mode allows multiple readers and a single writer to access the database simultaneously, which can help reduce locking issues in SQLite.
    print()

    # Error 2: Table doesn't exist
    print("2. sqlite3.OperationalError - No such table")
    try:
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM nonexistent_table")
    except sqlite3.OperationalError as e:
        print(f"   Example: {e}")
    finally:
        conn.close()
    print()

    # Error 3: Constraint violation
    print("3. sqlite3.IntegrityError - Constraint violation")
    print("   Example: Inserting duplicate unique key")
    print()

    print("--- Example 3: Checking Connection Status ---\n")

    print("```python")
    print("def is_connected(conn):")
    print("    try:")
    print("        conn.cursor().execute('SELECT 1')")
    print("        return True")
    print("    except sqlite3.Error:")
    print("        return False")
    print("```")
    print()


def demonstrate_best_practices():
    """
    Connection best practices
    """
    print("=" * 60)
    print("6. Connection Best Practices")
    print("=" * 60)

    print("\n✅ DO:")
    print("  1. Use context managers (with statement)")
    print("  2. Close connections when done")
    print("  3. Use connection pooling in production")
    print("  4. Store credentials in environment variables")
    print("  5. Handle exceptions properly")
    print("  6. Set appropriate timeouts")
    print("  7. Use prepared statements (parameters)")
    print("  8. Enable foreign key constraints (SQLite)")
    print("  9. Use row_factory for better results")
    print(" 10. Test connection before use")
    print()

    print("❌ DON'T:")
    print("  1. Leave connections open indefinitely")
    print("  2. Hardcode credentials in code")
    print("  3. Create new connection for each query")
    print("  4. Ignore connection errors")
    print("  5. Use string formatting for queries")
    print("  6. Share connections across threads without locking")
    print("  7. Commit after every single query (use transactions)")
    print()

    print("--- Connection String Security ---\n")

    print("❌ NEVER do this:")
    print("```python")
    print("conn = psycopg2.connect(")
    print("    'postgresql://admin:password123@localhost/mydb'")
    print(")")
    print("```")
    print()

    print("✅ ALWAYS do this:")
    print("```python")
    print("# In .env file:")
    print("# DATABASE_URL=postgresql://admin:password123@localhost/mydb")
    print()
    print("import os")
    print("conn = psycopg2.connect(os.getenv('DATABASE_URL'))")
    print("```")
    print()

    print("--- Reusable Connection Helper ---\n")

    print("```python")
    print("def get_database_connection(db_type='sqlite'):")
    print("    if db_type == 'sqlite':")
    print("        db_path = os.getenv('SQLITE_DB_PATH', 'app.db')")
    print("        conn = sqlite3.connect(db_path)")
    print("        conn.row_factory = sqlite3.Row")
    print("        conn.execute('PRAGMA foreign_keys = ON')")
    print("        return conn")
    print("    elif db_type == 'postgresql':")
    print("        return psycopg2.connect(os.getenv('DATABASE_URL'))")
    print("```")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("Database Connections in Python")
    print("=" * 60 + "\n")

    demonstrate_sqlite_connection()
    demonstrate_row_factory()
    demonstrate_connection_class()
    demonstrate_postgresql_connection()
    demonstrate_error_handling()
    demonstrate_best_practices()

    print("=" * 60)
    print("Database Connections Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
