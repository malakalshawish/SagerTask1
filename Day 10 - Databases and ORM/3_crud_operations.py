"""
CRUD Operations in Python
=========================
Complete guide to Create, Read, Update, Delete operations.
Build a practical task management system using raw SQL.

CRUD stands for:
- CREATE (Insert) - Add new data
- READ (Select) - Retrieve data
- UPDATE - Modify existing data
- DELETE - Remove data
"""

import sqlite3
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class DatabaseManager:
    """
    Database connection manager with context support
    """

    def __init__(self, db_path: str = "sample_databases/tasks.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn: Optional[sqlite3.Connection] = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row  # Return rows as dictionaries
        self.conn.execute("PRAGMA foreign_keys = ON")  # Enable foreign keys
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.conn.rollback()
        else:
            self.conn.commit()
        self.conn.close()

    def execute(self, sql: str, params: tuple = ()):
        """Execute a query"""
        return self.conn.cursor().execute(sql, params)

    def executemany(self, sql: str, params_list: List[tuple]):
        """Execute query with multiple parameter sets"""
        return self.conn.cursor().executemany(sql, params_list)

    def fetchall(self, sql: str, params: tuple = ()) -> List[sqlite3.Row]:
        """Execute query and fetch all results"""
        cursor = self.execute(sql, params)
        return cursor.fetchall()

    def fetchone(self, sql: str, params: tuple = ()) -> Optional[sqlite3.Row]:
        """Execute query and fetch one result"""
        cursor = self.execute(sql, params)
        return cursor.fetchone()


class TaskManager:
    """
    Complete task management system demonstrating CRUD operations
    """

    def __init__(self, db_path: str = "sample_databases/tasks.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Create database schema"""
        with DatabaseManager(self.db_path) as db:
            # Create tasks table
            db.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    status TEXT DEFAULT 'pending',
                    priority TEXT DEFAULT 'medium',
                    due_date DATE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create tags table
            db.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE
                )
            """)

            # Create task_tags junction table (many-to-many)
            db.execute("""
                CREATE TABLE IF NOT EXISTS task_tags (
                    task_id INTEGER,
                    tag_id INTEGER,
                    PRIMARY KEY (task_id, tag_id),
                    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
                    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
                )
            """)

    # ========================================
    # CREATE Operations
    # ========================================

    def create_task(
        self,
        title: str,
        description: str = None,
        status: str = 'pending',
        priority: str = 'medium',
        due_date: str = None
    ) -> int:
        """
        CREATE - Add a new task

        Args:
            title: Task title
            description: Task description
            status: Task status (pending/in_progress/completed)
            priority: Priority level (low/medium/high)
            due_date: Due date (YYYY-MM-DD format)

        Returns:
            ID of created task
        """
        with DatabaseManager(self.db_path) as db:
            cursor = db.execute("""
                INSERT INTO tasks (title, description, status, priority, due_date)
                VALUES (?, ?, ?, ?, ?)
            """, (title, description, status, priority, due_date))

            task_id = cursor.lastrowid
            print(f"✅ Created task #{task_id}: {title}")
            return task_id

    def create_tag(self, name: str) -> int:
        """
        CREATE - Add a new tag

        Args:
            name: Tag name

        Returns:
            ID of created tag
        """
        with DatabaseManager(self.db_path) as db:
            try:
                cursor = db.execute("INSERT INTO tags (name) VALUES (?)", (name,))
                tag_id = cursor.lastrowid
                print(f"✅ Created tag #{tag_id}: {name}")
                return tag_id
            except sqlite3.IntegrityError:
                # Tag already exists, get its ID
                row = db.fetchone("SELECT id FROM tags WHERE name = ?", (name,))
                return row['id']

    def add_tag_to_task(self, task_id: int, tag_name: str):
        """
        CREATE - Associate tag with task

        Args:
            task_id: Task ID
            tag_name: Tag name
        """
        tag_id = self.create_tag(tag_name)

        with DatabaseManager(self.db_path) as db:
            try:
                db.execute(
                    "INSERT INTO task_tags (task_id, tag_id) VALUES (?, ?)",
                    (task_id, tag_id)
                )
                print(f"✅ Added tag '{tag_name}' to task #{task_id}")
            except sqlite3.IntegrityError:
                print(f"ℹ️  Tag '{tag_name}' already on task #{task_id}")

    # ========================================
    # READ Operations
    # ========================================

    def get_task_by_id(self, task_id: int) -> Optional[Dict]:
        """
        READ - Get single task by ID

        Args:
            task_id: Task ID

        Returns:
            Task dict or None
        """
        with DatabaseManager(self.db_path) as db:
            row = db.fetchone("SELECT * FROM tasks WHERE id = ?", (task_id,))
            return dict(row) if row else None

    def get_all_tasks(self) -> List[Dict]:
        """
        READ - Get all tasks

        Returns:
            List of task dictionaries
        """
        with DatabaseManager(self.db_path) as db:
            rows = db.fetchall("SELECT * FROM tasks ORDER BY created_at DESC")
            return [dict(row) for row in rows]

    def get_tasks_by_status(self, status: str) -> List[Dict]:
        """
        READ - Get tasks filtered by status

        Args:
            status: Task status

        Returns:
            List of task dictionaries
        """
        with DatabaseManager(self.db_path) as db:
            rows = db.fetchall(
                "SELECT * FROM tasks WHERE status = ? ORDER BY created_at DESC",
                (status,)
            )
            return [dict(row) for row in rows]

    def get_tasks_by_priority(self, priority: str) -> List[Dict]:
        """
        READ - Get tasks filtered by priority

        Args:
            priority: Priority level

        Returns:
            List of task dictionaries
        """
        with DatabaseManager(self.db_path) as db:
            rows = db.fetchall(
                "SELECT * FROM tasks WHERE priority = ? ORDER BY due_date",
                (priority,)
            )
            return [dict(row) for row in rows]

    def search_tasks(self, keyword: str) -> List[Dict]:
        """
        READ - Search tasks by keyword in title or description

        Args:
            keyword: Search keyword

        Returns:
            List of task dictionaries
        """
        with DatabaseManager(self.db_path) as db:
            search_pattern = f"%{keyword}%"
            rows = db.fetchall("""
                SELECT * FROM tasks
                WHERE title LIKE ? OR description LIKE ?
                ORDER BY created_at DESC
            """, (search_pattern, search_pattern))
            return [dict(row) for row in rows]

    def get_task_tags(self, task_id: int) -> List[str]:
        """
        READ - Get all tags for a task

        Args:
            task_id: Task ID

        Returns:
            List of tag names
        """
        with DatabaseManager(self.db_path) as db:
            rows = db.fetchall("""
                SELECT tags.name
                FROM tags
                JOIN task_tags ON tags.id = task_tags.tag_id
                WHERE task_tags.task_id = ?
            """, (task_id,))
            return [row['name'] for row in rows]

    # ========================================
    # UPDATE Operations
    # ========================================

    def update_task(self, task_id: int, **kwargs) -> bool:
        """
        UPDATE - Update task fields

        Args:
            task_id: Task ID
            **kwargs: Fields to update (title, description, status, priority, due_date)

        Returns:
            True if updated, False if not found
        """
        if not kwargs:
            print("⚠️  No fields to update")
            return False

        # Build dynamic UPDATE query
        fields = []
        values = []
        for key, value in kwargs.items():
            if key in ['title', 'description', 'status', 'priority', 'due_date']:
                fields.append(f"{key} = ?")
                values.append(value)

        if not fields:
            print("⚠️  No valid fields to update")
            return False

        # Add updated_at timestamp
        fields.append("updated_at = CURRENT_TIMESTAMP")
        values.append(task_id)

        sql = f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?"

        with DatabaseManager(self.db_path) as db:
            cursor = db.execute(sql, tuple(values))

            if cursor.rowcount > 0:
                print(f"✅ Updated task #{task_id}")
                return True
            else:
                print(f"❌ Task #{task_id} not found")
                return False

    def update_task_status(self, task_id: int, status: str) -> bool:
        """
        UPDATE - Update task status

        Args:
            task_id: Task ID
            status: New status

        Returns:
            True if updated
        """
        return self.update_task(task_id, status=status)

    def mark_task_complete(self, task_id: int) -> bool:
        """
        UPDATE - Mark task as completed

        Args:
            task_id: Task ID

        Returns:
            True if updated
        """
        return self.update_task_status(task_id, 'completed')

    # ========================================
    # DELETE Operations
    # ========================================

    def delete_task(self, task_id: int) -> bool:
        """
        DELETE - Delete a task

        Args:
            task_id: Task ID

        Returns:
            True if deleted, False if not found
        """
        with DatabaseManager(self.db_path) as db:
            cursor = db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

            if cursor.rowcount > 0:
                print(f"✅ Deleted task #{task_id}")
                return True
            else:
                print(f"❌ Task #{task_id} not found")
                return False

    def delete_completed_tasks(self) -> int:
        """
        DELETE - Delete all completed tasks

        Returns:
            Number of tasks deleted
        """
        with DatabaseManager(self.db_path) as db:
            cursor = db.execute("DELETE FROM tasks WHERE status = 'completed'")
            count = cursor.rowcount
            print(f"✅ Deleted {count} completed task(s)")
            return count

    def remove_tag_from_task(self, task_id: int, tag_name: str) -> bool:
        """
        DELETE - Remove tag from task

        Args:
            task_id: Task ID
            tag_name: Tag name

        Returns:
            True if removed
        """
        with DatabaseManager(self.db_path) as db:
            cursor = db.execute("""
                DELETE FROM task_tags
                WHERE task_id = ? AND tag_id = (
                    SELECT id FROM tags WHERE name = ?
                )
            """, (task_id, tag_name))

            if cursor.rowcount > 0:
                print(f"✅ Removed tag '{tag_name}' from task #{task_id}")
                return True
            else:
                print(f"❌ Tag not found on task")
                return False

    # ========================================
    # Utility Methods
    # ========================================

    def get_statistics(self) -> Dict:
        """Get task statistics"""
        with DatabaseManager(self.db_path) as db:
            stats = {}

            # Total tasks
            row = db.fetchone("SELECT COUNT(*) as count FROM tasks")
            stats['total'] = row['count']

            # By status
            rows = db.fetchall("""
                SELECT status, COUNT(*) as count
                FROM tasks
                GROUP BY status
            """)
            stats['by_status'] = {row['status']: row['count'] for row in rows}

            # By priority
            rows = db.fetchall("""
                SELECT priority, COUNT(*) as count
                FROM tasks
                GROUP BY priority
            """)
            stats['by_priority'] = {row['priority']: row['count'] for row in rows}

            return stats

    def print_task(self, task: Dict):
        """Pretty print a task"""
        print(f"\n📋 Task #{task['id']}: {task['title']}")
        print(f"   Status: {task['status']}")
        print(f"   Priority: {task['priority']}")
        if task['description']:
            print(f"   Description: {task['description']}")
        if task['due_date']:
            print(f"   Due: {task['due_date']}")

        # Get tags
        tags = self.get_task_tags(task['id'])
        if tags:
            print(f"   Tags: {', '.join(tags)}")

        print(f"   Created: {task['created_at']}")


def demonstrate_crud_operations():
    """
    Demonstrate complete CRUD operations
    """
    print("=" * 60)
    print("CRUD Operations Demonstration")
    print("=" * 60)

    # Clean slate
    db_path = "sample_databases/tasks.db"
    if Path(db_path).exists():
        Path(db_path).unlink()

    # Create task manager
    tm = TaskManager(db_path)

    print("\n" + "=" * 60)
    print("CREATE Operations")
    print("=" * 60 + "\n")

    # Create tasks
    task1_id = tm.create_task(
        "Complete Python internship",
        "Learn databases and ORMs",
        status="in_progress",
        priority="high",
        due_date="2024-04-01"
    )

    task2_id = tm.create_task(
        "Read SQLAlchemy documentation",
        "Understanding ORM concepts",
        priority="medium"
    )

    task3_id = tm.create_task(
        "Build sample project",
        "Create a task management API",
        priority="high"
    )

    # Add tags
    tm.add_tag_to_task(task1_id, "python")
    tm.add_tag_to_task(task1_id, "internship")
    tm.add_tag_to_task(task2_id, "python")
    tm.add_tag_to_task(task2_id, "database")
    tm.add_tag_to_task(task3_id, "project")

    print("\n" + "=" * 60)
    print("READ Operations")
    print("=" * 60 + "\n")

    # Get all tasks
    print("--- All Tasks ---")
    tasks = tm.get_all_tasks()
    for task in tasks:
        tm.print_task(task)

    # Get by status
    print("\n--- In Progress Tasks ---")
    tasks = tm.get_tasks_by_status("in_progress")
    print(f"Found {len(tasks)} task(s)")
    for task in tasks:
        print(f"  - {task['title']}")

    # Get by priority
    print("\n--- High Priority Tasks ---")
    tasks = tm.get_tasks_by_priority("high")
    print(f"Found {len(tasks)} task(s)")
    for task in tasks:
        print(f"  - {task['title']}")

    # Search
    print("\n--- Search: 'Python' ---")
    tasks = tm.search_tasks("Python")
    print(f"Found {len(tasks)} task(s)")
    for task in tasks:
        print(f"  - {task['title']}")

    print("\n" + "=" * 60)
    print("UPDATE Operations")
    print("=" * 60 + "\n")

    # Update task
    tm.update_task(
        task2_id,
        status="completed",
        description="Completed reading - learned a lot!"
    )

    # Mark complete
    tm.mark_task_complete(task1_id)

    # Show updated task
    task = tm.get_task_by_id(task1_id)
    tm.print_task(task)

    print("\n" + "=" * 60)
    print("DELETE Operations")
    print("=" * 60 + "\n")

    # Remove tag
    tm.remove_tag_from_task(task1_id, "internship")

    # Delete completed tasks
    tm.delete_completed_tasks()

    # Check remaining
    print("\n--- Remaining Tasks ---")
    tasks = tm.get_all_tasks()
    print(f"Total: {len(tasks)} task(s)")

    print("\n" + "=" * 60)
    print("Statistics")
    print("=" * 60 + "\n")

    stats = tm.get_statistics()
    print(f"Total tasks: {stats['total']}")
    print(f"\nBy status:")
    for status, count in stats['by_status'].items():
        print(f"  {status}: {count}")
    print(f"\nBy priority:")
    for priority, count in stats['by_priority'].items():
        print(f"  {priority}: {count}")


def main():
    """Main function"""
    print("\n" + "=" * 60)
    print("CRUD Operations with Python & SQL")
    print("=" * 60 + "\n")

    demonstrate_crud_operations()

    print("\n" + "=" * 60)
    print("CRUD Operations Complete!")
    print("=" * 60)
    print("\n💾 Database: sample_databases/tasks.db")
    print("💡 Try opening it with DB Browser for SQLite!")


if __name__ == "__main__":
    main()
