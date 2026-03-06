"""
SQL Basics with Python
======================
Learn fundamental SQL operations using Python's built-in sqlite3 module.
Covers: SELECT, INSERT, UPDATE, DELETE, and basic SQL syntax.

Why SQLite?
- Built into Python (no installation needed)
- Perfect for learning
- File-based (easy to manage)
- Full SQL support
"""

import sqlite3
from pathlib import Path
from typing import List, Tuple, Optional


def create_connection(db_path: str = "sample_databases/learning.db") -> sqlite3.Connection:
    """
    Create a database connection

    Args:
        db_path: Path to SQLite database file

    Returns:
        Connection object
    """
    # Create directory if it doesn't exist
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)

    # Connect to database (creates file if doesn't exist)
    conn = sqlite3.connect(db_path)

    # Enable foreign key constraints (disabled by default in SQLite)
    #PRAGMA statements are used to modify the behavior of the database connection
    #Turns on foreign key checks to ensure referential integrity between tables
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def demonstrate_create_table():
    """
    CREATE TABLE - Define database structure
    """
    print("=" * 60)
    print("1. CREATE TABLE - Creating Database Tables")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor() #Cursor object allows us to execute SQL commands and interact with the database

    print("\nWhat is CREATE TABLE?")
    print("- Defines the structure of data")
    print("- Specifies columns and their types")
    print("- Sets constraints (PRIMARY KEY, NOT NULL, etc.)")
    print()

    print("--- Example 1: Creating Users Table ---\n")

    # Drop table if exists (for clean demo)
    cursor.execute("DROP TABLE IF EXISTS users")

    # CREATE TABLE syntax
    create_users_sql = """
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL UNIQUE,
        age INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """

    print("SQL:")
    print(create_users_sql)

    cursor.execute(create_users_sql)
    conn.commit()

    print("✅ Users table created!")
    print()

    print("--- Example 2: Creating Posts Table (with Foreign Key) ---\n")

    cursor.execute("DROP TABLE IF EXISTS posts")

    create_posts_sql = """
    CREATE TABLE posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        content TEXT,
        published BOOLEAN DEFAULT 0,
        views INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """

    print("SQL:")
    print(create_posts_sql)

    cursor.execute(create_posts_sql)
    conn.commit()

    print("✅ Posts table created!")
    print()

    print("--- Data Types in SQLite ---\n")
    print("INTEGER  - Whole numbers (1, 42, -100)")
    print("REAL     - Floating point (3.14, -0.5)")
    print("TEXT     - Strings ('hello', 'john@example.com')")
    print("BLOB     - Binary data (images, files)")
    print("NULL     - No value")
    print()

    print("--- Common Constraints ---\n")
    print("PRIMARY KEY       - Unique identifier for each row")
    print("AUTOINCREMENT     - Auto-generate increasing numbers")
    print("NOT NULL          - Field must have a value")
    print("UNIQUE            - No duplicate values allowed")
    print("DEFAULT           - Default value if none provided")
    print("FOREIGN KEY       - Link to another table")
    print()

    conn.close()


def demonstrate_insert():
    """
    INSERT - Add new data to tables
    """
    print("=" * 60)
    print("2. INSERT - Adding Data to Tables")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor()

    print("\n--- Example 1: INSERT Single Row ---\n")

    # Method 1: Direct values
    insert_sql = """
    INSERT INTO users (username, email, age)
    VALUES ('john_doe', 'john@example.com', 28)
    """

    print("SQL:")
    print(insert_sql)

    cursor.execute(insert_sql)
    conn.commit()

    print(f"✅ Inserted 1 user (ID: {cursor.lastrowid})")
    print()

    print("--- Example 2: INSERT with Parameters (SAFE!) ---\n")

    # Method 2: Using parameters (prevents SQL injection!)
    insert_sql = """
    INSERT INTO users (username, email, age)
    VALUES (?, ?, ?)
    """
    #how does it know the values to insert? The values are provided as a tuple in the second argument of the execute() method. 
    #The placeholders (?) in the SQL statement are replaced with the corresponding values from the tuple, ensuring that the data is properly escaped and preventing SQL injection attacks.
    #how are values inserted? The execute() method takes the SQL statement with placeholders and the tuple of values, and safely inserts the data into the database. 
    #The database engine handles the insertion, ensuring that the values are correctly formatted and escaped.
    print("SQL:")
    print(insert_sql)
    print("\nParameters: ('jane_smith', 'jane@example.com', 25)")

    cursor.execute(insert_sql, ('jane_smith', 'jane@example.com', 25))
    conn.commit()

    print(f"✅ Inserted 1 user (ID: {cursor.lastrowid})")
    print()

    print("--- Example 3: INSERT Multiple Rows ---\n")

    users_data = [
        ('alice_wonder', 'alice@example.com', 30),
        ('bob_builder', 'bob@example.com', 35),
        ('charlie_brown', 'charlie@example.com', 22)
    ]

    print("Inserting multiple users:")
    for username, email, age in users_data:
        print(f"  - {username}, {email}, {age}")
    print()

    cursor.executemany(insert_sql, users_data)
    conn.commit()

    print(f"✅ Inserted {cursor.rowcount} users")
    print()

    print("--- Example 4: INSERT Posts ---\n")

    posts_data = [
        (1, 'Getting Started with Python', 'Python is an amazing programming language...', 1, 150),
        (1, 'SQL Basics Tutorial', 'Learn SQL fundamentals...', 1, 230),
        (2, 'Web Development 101', 'Introduction to web development...', 1, 89),
        (3, 'Data Science Tips', 'Top tips for data science beginners...', 0, 45),
    ]

    insert_post_sql = """
    INSERT INTO posts (user_id, title, content, published, views)
    VALUES (?, ?, ?, ?, ?)
    """

    cursor.executemany(insert_post_sql, posts_data) #The executemany() method is used to execute the same SQL statement multiple times with different parameters.
    conn.commit()

    print(f"✅ Inserted {len(posts_data)} posts")
    print()

    print("--- Security Warning! ---\n")
    print("❌ NEVER do this (SQL Injection risk):")
    print("   cursor.execute(f\"INSERT INTO users VALUES ('{username}')\")")
    print()
    print("✅ ALWAYS use parameters:")
    print("   cursor.execute('INSERT INTO users VALUES (?)', (username,))")
    print()

    conn.close()


def demonstrate_select():
    """
    SELECT - Read/retrieve data from tables
    """
    print("=" * 60)
    print("3. SELECT - Retrieving Data")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor()

    print("\n--- Example 1: SELECT All Columns ---\n")

    select_sql = "SELECT * FROM users"
    print("SQL:", select_sql)
    print()

    cursor.execute(select_sql)
    rows = cursor.fetchall() #fetchall() retrieves all rows from the result of the executed query and returns them as a list of tuples. 
    #Each tuple represents a row of data, with the values corresponding to the columns selected in the query.

    print(f"Found {len(rows)} users:")
    for row in rows:
        print(f"  {row}")
    print()

    print("--- Example 2: SELECT Specific Columns ---\n")

    select_sql = "SELECT username, email FROM users"
    print("SQL:", select_sql)
    print()

    cursor.execute(select_sql)
    rows = cursor.fetchall()

    print("Users:")
    for username, email in rows:
        print(f"  {username:20} {email}")
    print()

    print("--- Example 3: SELECT with WHERE (Filtering) ---\n")

    select_sql = "SELECT * FROM users WHERE age >= ?"
    print("SQL:", select_sql)
    print("Parameter: 30")
    print()

    cursor.execute(select_sql, (30,))
    rows = cursor.fetchall()

    print(f"Users aged 30+:")
    for row in rows:
        print(f"  {row[1]} (age: {row[3]})")
    print()

    print("--- Example 4: SELECT with ORDER BY (Sorting) ---\n")

    select_sql = "SELECT username, age FROM users ORDER BY age DESC"
    print("SQL:", select_sql)
    print()

    cursor.execute(select_sql)
    rows = cursor.fetchall()

    print("Users sorted by age (oldest first):")
    for username, age in rows:
        print(f"  {username:20} {age}")
    print()

    print("--- Example 5: SELECT with LIMIT ---\n")

    select_sql = "SELECT username, email FROM users LIMIT 3"
    print("SQL:", select_sql)
    print()

    cursor.execute(select_sql)
    rows = cursor.fetchall()

    print("First 3 users:")
    for username, email in rows:
        print(f"  {username:20} {email}")
    print()

    print("--- Example 6: SELECT with COUNT (Aggregation) ---\n")

    select_sql = "SELECT COUNT(*) FROM users"
    print("SQL:", select_sql)
    print()

    cursor.execute(select_sql)
    count = cursor.fetchone()[0]

    print(f"Total users: {count}")
    print()

    print("--- Example 7: SELECT with JOIN ---\n")

    select_sql = """
    SELECT users.username, posts.title, posts.views
    FROM posts
    JOIN users ON posts.user_id = users.id
    WHERE posts.published = 1
    ORDER BY posts.views DESC
    """
    print("SQL:")
    print(select_sql)
    print()

    cursor.execute(select_sql)
    rows = cursor.fetchall()

    print("Published posts with authors:")
    for username, title, views in rows:
        print(f"  {username:15} | {title[:30]:30} | {views:4} views")
    print()

    conn.close()


def demonstrate_update():
    """
    UPDATE - Modify existing data
    """
    print("=" * 60)
    print("4. UPDATE - Modifying Data")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor()

    print("\n--- Example 1: UPDATE Single Row ---\n")

    # Show before
    cursor.execute("SELECT username, age FROM users WHERE username = ?", ('john_doe',))
    before = cursor.fetchone()
    print(f"Before: {before[0]} - Age: {before[1]}")

    # Update
    update_sql = "UPDATE users SET age = ? WHERE username = ?"
    cursor.execute(update_sql, (29, 'john_doe'))
    conn.commit()

    # Show after
    cursor.execute("SELECT username, age FROM users WHERE username = ?", ('john_doe',))
    after = cursor.fetchone()
    print(f"After:  {after[0]} - Age: {after[1]}")
    print(f"✅ Updated {cursor.rowcount} row(s)")
    print()

    print("--- Example 2: UPDATE Multiple Columns ---\n")

    update_sql = """
    UPDATE users
    SET age = ?, email = ?
    WHERE username = ?
    """
    #how does this prevent SQL injection? By using parameterized queries, the values are safely escaped and
    #treated as data rather than executable code. This prevents attackers from injecting malicious SQL through user input.
    #so what if its treated as data? The database engine will handle the values as literal data, ensuring that they are properly escaped
    #and do not interfere with the structure of the SQL command. This means that even if an attacker tries to inject SQL code through the parameters, 
    #it will not be executed as part of the query, thus protecting the database from potential harm.
    cursor.execute(update_sql, (26, 'jane.smith@example.com', 'jane_smith'))
    conn.commit()

    print(f"✅ Updated {cursor.rowcount} row(s)")
    print()

    print("--- Example 3: UPDATE Multiple Rows ---\n")

    # Increment views for all published posts
    update_sql = """
    UPDATE posts
    SET views = views + 10
    WHERE published = 1
    """

    cursor.execute(update_sql)
    conn.commit()

    print(f"✅ Updated {cursor.rowcount} posts (added 10 views each)")
    print()

    print("--- Example 4: UPDATE with Complex WHERE ---\n")

    update_sql = """
    UPDATE posts
    SET published = 1
    WHERE user_id = ? AND views > ?
    """

    cursor.execute(update_sql, (3, 40))
    conn.commit()

    print(f"✅ Published {cursor.rowcount} post(s)")
    print()

    print("--- ⚠️ Warning! ---\n")
    print("UPDATE without WHERE updates ALL rows!")
    print("❌ UPDATE users SET age = 30  -- Updates EVERYONE!")
    print("✅ UPDATE users SET age = 30 WHERE id = 1  -- Safe")
    print()

    conn.close()


def demonstrate_delete():
    """
    DELETE - Remove data from tables
    """
    print("=" * 60)
    print("5. DELETE - Removing Data")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor()

    print("\n--- Example 1: DELETE Single Row ---\n")

    # Show before
    cursor.execute("SELECT COUNT(*) FROM users")
    before_count = cursor.fetchone()[0]#fetchone() retrieves the next row of a query result set and returns a single sequence, or None when no more data is available.
    print(f"Users before delete: {before_count}")

    # Delete
    delete_sql = "DELETE FROM users WHERE username = ?"
    cursor.execute(delete_sql, ('charlie_brown',))
    conn.commit()

    # Show after
    cursor.execute("SELECT COUNT(*) FROM users")
    after_count = cursor.fetchone()[0]
    print(f"Users after delete:  {after_count}")
    print(f"✅ Deleted {cursor.rowcount} user(s)")
    print()

    print("--- Example 2: DELETE with Complex WHERE ---\n")

    # Delete unpublished posts with low views
    delete_sql = """
    DELETE FROM posts
    WHERE published = 0 AND views < 50
    """

    cursor.execute(delete_sql)
    conn.commit()

    print(f"✅ Deleted {cursor.rowcount} unpublished post(s) with < 50 views")
    print()

    print("--- Example 3: DELETE with JOIN (using subquery) ---\n")

    # Delete posts by users younger than 25
    delete_sql = """
    DELETE FROM posts
    WHERE user_id IN (
        SELECT id FROM users WHERE age < 25
    )
    """

    cursor.execute(delete_sql)
    conn.commit()

    print(f"✅ Deleted {cursor.rowcount} post(s) by users under 25")
    print()

    print("--- ⚠️ DANGER! ---\n")
    print("DELETE without WHERE removes ALL rows!")
    print("❌ DELETE FROM users  -- Deletes EVERYTHING!")
    print("✅ DELETE FROM users WHERE id = 1  -- Safe")
    print()
    print("💡 Tip: Use SELECT first to verify what will be deleted:")
    print("   SELECT * FROM users WHERE age < 25")
    print("   Then: DELETE FROM users WHERE age < 25")
    print()

    conn.close()


def demonstrate_transactions():
    """
    Transactions - Ensure data consistency
    """
    print("=" * 60)
    print("6. Transactions - Keeping Data Consistent")
    print("=" * 60)

    conn = create_connection()
    cursor = conn.cursor()

    print("\nWhat are Transactions?")
    print("- Group of SQL operations")
    print("- Either ALL succeed or NONE do (atomic)")
    print("- Ensures data consistency")
    print()

    print("--- Example: Bank Transfer (Transaction) ---\n")

    try:
        # Create accounts table
        cursor.execute("DROP TABLE IF EXISTS accounts")
        cursor.execute("""
            CREATE TABLE accounts (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                balance REAL DEFAULT 0
            )
        """)

        # Insert sample accounts
        cursor.execute("INSERT INTO accounts VALUES (1, 'Alice', 1000)")
        cursor.execute("INSERT INTO accounts VALUES (2, 'Bob', 500)")
        conn.commit()

        print("Initial balances:")
        cursor.execute("SELECT name, balance FROM accounts")
        for name, balance in cursor.fetchall():
            print(f"  {name}: ${balance}")
        print()

        # Start transaction: Transfer $200 from Alice to Bob
        print("Transferring $200 from Alice to Bob...")

        cursor.execute("UPDATE accounts SET balance = balance - 200 WHERE id = 1")
        cursor.execute("UPDATE accounts SET balance = balance + 200 WHERE id = 2")

        # Commit transaction
        conn.commit()
        print("✅ Transaction committed!")
        print()

        print("Final balances:")
        cursor.execute("SELECT name, balance FROM accounts")
        for name, balance in cursor.fetchall():
            print(f"  {name}: ${balance}")
        print()

    except Exception as e:
        # Rollback on error
        conn.rollback()
        print(f"❌ Error: {e}")
        print("Transaction rolled back!")

    print("--- Transaction Commands ---\n")
    print("conn.commit()    - Save all changes")
    print("conn.rollback()  - Undo all changes since last commit")
    print()

    conn.close()


def demonstrate_best_practices():
    """
    SQL best practices and tips
    """
    print("=" * 60)
    print("7. Best Practices")
    print("=" * 60)

    print("\n✅ DO:")
    print("  1. Use parameterized queries (prevent SQL injection)")
    print("  2. Always close connections")
    print("  3. Use transactions for multiple related operations")
    print("  4. Create indexes for frequently queried columns")
    print("  5. Use LIMIT when testing queries")
    print("  6. Validate data before inserting")
    print("  7. Use meaningful table and column names")
    print("  8. Add NOT NULL constraints where appropriate")
    print("  9. Test queries with SELECT before UPDATE/DELETE")
    print(" 10. Handle exceptions properly")
    print()

    print("❌ DON'T:")
    print("  1. Use string formatting for SQL queries")
    print("  2. Leave connections open unnecessarily")
    print("  3. Use SELECT * in production (specify columns)")
    print("  4. Forget to commit changes")
    print("  5. Use UPDATE/DELETE without WHERE carelessly")
    print("  6. Store sensitive data unencrypted") #how to encrypt data? You can use libraries like cryptography to encrypt sensitive data before storing it in the database. 
    #This way, even if the database is compromised, the sensitive information remains protected.
    print("  7. Use reserved keywords as column names")
    print()

    print("--- Safe Query Pattern ---\n")
    print("```python")
    print("def safe_query_example():")
    print("    conn = create_connection()")
    print("    try:")
    print("        cursor = conn.cursor()")
    print("        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))")
    print("        result = cursor.fetchall()")
    print("        conn.commit()")
    print("        return result")
    print("    except Exception as e:")
    print("        conn.rollback()")
    print("        print(f'Error: {e}')")
    print("    finally:")
    print("        conn.close()")
    print("```")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("SQL Basics with Python")
    print("=" * 60 + "\n")

    # Clean slate - remove old database
    db_path = Path("sample_databases/learning.db")
    if db_path.exists():
        db_path.unlink()

    demonstrate_create_table()
    demonstrate_insert()
    demonstrate_select()
    demonstrate_update()
    demonstrate_delete()
    demonstrate_transactions()
    demonstrate_best_practices()

    print("=" * 60)
    print("SQL Basics Complete!")
    print("=" * 60)
    print(f"\n📁 Database created at: {db_path}")
    print("💡 You can open this with any SQLite viewer")


if __name__ == "__main__":
    main()
