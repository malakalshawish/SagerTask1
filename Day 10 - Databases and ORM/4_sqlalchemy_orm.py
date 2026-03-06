"""
Introduction to SQLAlchemy ORM
===============================
Learn Object-Relational Mapping (ORM) with SQLAlchemy.

What is ORM?
- Maps Python classes to database tables
- Python objects represent database rows
- No need to write raw SQL
- Database-agnostic code
- Automatic relationship management

Why use ORM?
✅ Write Python instead of SQL
✅ Safer (prevents SQL injection)
✅ Easier to maintain
✅ Database-independent
✅ Built-in validation
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from pathlib import Path

# Create base class for declarative models
Base = declarative_base() # This is the base class for all ORM models. It provides the metadata and mapping functionality.


# ========================================
# Define Models (ORM Classes)
# ========================================

class User(Base):
    """
    User model - represents users table
    """
    __tablename__ = 'users' #its a private variable that tells SQLAlchemy the name of the table in the database that this class maps to.
    # Define columns, primary key, and relationships. Each attribute corresponds to a column in the database table.

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    full_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship: One user has many posts
    posts = relationship('Post', back_populates='author', cascade='all, delete-orphan') #relationship() is used to define the relationship between the User and Post models.
    #It allows us to access a user's posts via user.posts and automatically handles the foreign key relationship.
    #cascade='all, delete-orphan' means that if a User is deleted, all their related Post objects will also be deleted (orphaned posts will be removed).

    def __repr__(self): #__repr__ is a special method that defines the string representation of the object, useful for debugging and logging.
        return f"<User(id={self.id}, username='{self.username}')>"

    def __str__(self): #__str__ is another special method that defines a more user-friendly string representation of the object, used when printing the object.
        return f"{self.username} ({self.email})"


class Post(Base):
    """
    Post model - represents posts table
    """
    __tablename__ = 'posts'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    content = Column(Text)
    published = Column(Boolean, default=False)
    views = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Foreign key
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)

    # Relationship: Many posts belong to one user
    author = relationship('User', back_populates='posts') # This defines the relationship between the Post and User models.
    #back_populates='posts' tells SQLAlchemy that the User model has a corresponding relationship called 'posts' that points back to this Post model.

    def __repr__(self): 
        return f"<Post(id={self.id}, title='{self.title}')>"

    def __str__(self):
        return f"{self.title} by {self.author.username if self.author else 'Unknown'}"


def demonstrate_setup():
    """
    Setting up SQLAlchemy
    """
    print("=" * 60)
    print("1. SQLAlchemy Setup")
    print("=" * 60 + "\n")

    print("--- Step 1: Create Engine ---\n")

    # Create database directory
    Path("sample_databases").mkdir(exist_ok=True)

    # Create engine (connection to database)
    engine = create_engine('sqlite:///sample_databases/blog.db', echo=False)
    print("✅ Engine created")
    print(f"   Database: blog.db")
    print(f"   Dialect: {engine.dialect.name}")
    print()

    print("--- Step 2: Create Tables ---\n")

    # Create all tables defined by Base
    Base.metadata.create_all(engine)
    print("✅ Tables created from models")
    print("   - users")
    print("   - posts")
    print()

    print("--- Step 3: Create Session ---\n")

    #factory function is a function that creates and returns a new object (in this case, a Session class).
    #it is a creational design pattern that abstracts away the details of object creation, allowing us to easily
    #create new sessions without worrying about the underlying implementation.

    # Create session factory
    Session = sessionmaker(bind=engine) # sessionmaker() is a factory function that creates a new Session class. 
    #We bind it to our engine so that any session created from this factory will be connected to our database.
    session = Session()
    print("✅ Session created (for database operations)")
    print()

    return engine, session


def demonstrate_create_operations(session):
    """
    CREATE - Adding data with ORM
    """
    print("=" * 60)
    print("2. CREATE Operations (Adding Data)")
    print("=" * 60 + "\n")

    print("--- Creating Users ---\n")

    # Create user objects
    user1 = User(
        username='alice',
        email='alice@example.com',
        full_name='Alice Wonder'
    )

    user2 = User(
        username='bob',
        email='bob@example.com',
        full_name='Bob Builder'
    )

    user3 = User(
        username='charlie',
        email='charlie@example.com',
        full_name='Charlie Brown'
    )

    print("Created user objects:")
    print(f"  {user1}")
    print(f"  {user2}")
    print(f"  {user3}")
    print()

    #a session is a workspace for interacting with the database.
    #It manages the state of objects and handles transactions.
    #do they share the same session? yes, they do. they are all using the same session object that was created in the demonstrate_setup() function.
    # Add to session
    session.add(user1)
    session.add(user2)
    session.add(user3)
    print("✅ Added users to session")

    # Commit to database
    session.commit()
    print("✅ Committed to database")
    print()

    print("--- Creating Posts ---\n")

    # Create posts
    post1 = Post(
        title="Getting Started with Python",
        content="Python is an amazing programming language...",
        published=True,
        views=150,
        author=user1  # Set relationship
    )

    post2 = Post(
        title="SQL vs NoSQL Databases",
        content="Understanding different database types...",
        published=True,
        views=89,
        author=user1
    )

    post3 = Post(
        title="Introduction to ORMs",
        content="Object-Relational Mapping explained...",
        published=False,
        views=0,
        author=user2
    )

    # Add multiple objects at once
    session.add_all([post1, post2, post3])
    session.commit()

    print("✅ Created 3 posts")
    print(f"  - {post1.title} by {post1.author.username}")
    print(f"  - {post2.title} by {post2.author.username}")
    print(f"  - {post3.title} by {post3.author.username}")
    print()


def demonstrate_read_operations(session):
    """
    READ - Querying data with ORM
    """
    print("=" * 60)
    print("3. READ Operations (Querying Data)")
    print("=" * 60 + "\n")

    print("--- Get All Users ---\n")

    users = session.query(User).all()
    print(f"Found {len(users)} users:")
    for user in users:
        print(f"  {user}")
    print()

    print("--- Get User by ID ---\n")

    user = session.query(User).filter(User.id == 1).first()
    # or: user = session.query(User).get(1)  # Deprecated in SQLAlchemy 2.0
    print(f"User #1: {user}")
    print()

    print("--- Filter Users ---\n")

    # Filter by username
    user = session.query(User).filter(User.username == 'alice').first()
    print(f"User with username 'alice': {user}")

    # Filter with multiple conditions
    users = session.query(User).filter(
        User.is_active == True
    ).all()
    print(f"\nActive users: {len(users)}")
    print()

    print("--- Get Posts with Author ---\n")

    posts = session.query(Post).filter(Post.published == True).all()
    print(f"Published posts:")
    for post in posts:
        print(f"  - {post.title}")
        print(f"    By: {post.author.username}")
        print(f"    Views: {post.views}")
    print()

    print("--- Get User's Posts (via Relationship) ---\n")

    user = session.query(User).filter(User.username == 'alice').first()
    print(f"Posts by {user.username}:")
    for post in user.posts:
        print(f"  - {post.title} ({'published' if post.published else 'draft'})")
    print()

    print("--- Ordering Results ---\n")

    # Order by views (descending)
    posts = session.query(Post).order_by(Post.views.desc()).all()
    print("Posts by popularity:")
    for post in posts:
        print(f"  {post.views:4d} views - {post.title}")
    print()

    print("--- Limit Results ---\n")

    posts = session.query(Post).limit(2).all()
    print(f"First 2 posts:")
    for post in posts:
        print(f"  - {post.title}")
    print()

    print("--- Count Results ---\n")

    count = session.query(User).count()
    print(f"Total users: {count}")

    count = session.query(Post).filter(Post.published == True).count()
    print(f"Published posts: {count}")
    print()

    print("--- Filter with LIKE (pattern matching) ---\n")

    posts = session.query(Post).filter(Post.title.like('%Python%')).all()
    print("Posts with 'Python' in title:")
    for post in posts:
        print(f"  - {post.title}")
    print()

    print("--- Filter with IN ---\n")

    users = session.query(User).filter(User.username.in_(['alice', 'bob'])).all()
    print("Users 'alice' or 'bob':")
    for user in users:
        print(f"  - {user.username}")
    print()


def demonstrate_update_operations(session):
    """
    UPDATE - Modifying data with ORM
    """
    print("=" * 60)
    print("4. UPDATE Operations (Modifying Data)")
    print("=" * 60 + "\n")

    print("--- Update Single Object ---\n")

    # Get user
    user = session.query(User).filter(User.username == 'alice').first()
    print(f"Before: {user.full_name}")

    # Modify attribute
    user.full_name = "Alice Wonderland"

    # Commit changes
    session.commit()
    print(f"After:  {user.full_name}")
    print("✅ Updated user")
    print()

    print("--- Update Multiple Fields ---\n")

    post = session.query(Post).filter(Post.id == 1).first()
    print(f"Before: Title='{post.title}', Views={post.views}")

    post.title = "Getting Started with Python - Updated"
    post.views += 50  # Increment views

    session.commit()
    print(f"After:  Title='{post.title}', Views={post.views}")
    print("✅ Updated post")
    print()

    print("--- Bulk Update ---\n")

    # Publish all unpublished posts
    updated_count = session.query(Post).filter(
        Post.published == False
    ).update({'published': True})

    session.commit()
    print(f"✅ Published {updated_count} post(s)")
    print()


def demonstrate_delete_operations(session):
    """
    DELETE - Removing data with ORM
    """
    print("=" * 60)
    print("5. DELETE Operations (Removing Data)")
    print("=" * 60 + "\n")

    print("--- Delete Single Object ---\n")

    # Create a temporary user to delete
    temp_user = User(
        username='temp_user',
        email='temp@example.com'
    )
    session.add(temp_user)
    session.commit()
    print(f"Created: {temp_user}")

    # Delete it
    session.delete(temp_user)
    session.commit()
    print(f"✅ Deleted temp_user")
    print()

    print("--- Bulk Delete ---\n")

    # Create some test posts
    test_posts = [
        Post(title=f"Test Post {i}", content="Test", user_id=1)
        for i in range(3)
    ]
    session.add_all(test_posts)
    session.commit()
    print(f"Created {len(test_posts)} test posts")

    # Delete posts with low views
    deleted_count = session.query(Post).filter(
        Post.views < 10
    ).delete()

    session.commit()
    print(f"✅ Deleted {deleted_count} post(s) with < 10 views")
    print()

    print("--- Cascade Delete ---\n")

    # When a user is deleted, their posts are automatically deleted
    # (because of cascade='all, delete-orphan' in relationship)
    user = session.query(User).filter(User.username == 'charlie').first()
    if user:
        posts_count = len(user.posts)
        print(f"User 'charlie' has {posts_count} post(s)")

        session.delete(user)
        session.commit()
        print(f"✅ Deleted user 'charlie' and {posts_count} post(s) (cascade)")
    print()


def demonstrate_advanced_queries(session):
    """
    Advanced querying techniques
    """
    print("=" * 60)
    print("6. Advanced Queries")
    print("=" * 60 + "\n")

    print("--- Join Queries ---\n")

    # Explicit join
    results = session.query(Post, User).join(User).all()
    print(f"Posts with authors:")
    for post, user in results:
        print(f"  - {post.title} by {user.username}")
    print()

    print("--- Aggregation ---\n")

    from sqlalchemy import func

    # Count posts per user
    results = session.query(
        User.username,
        func.count(Post.id).label('post_count')
    ).join(Post).group_by(User.username).all()

    print("Posts per user:")
    for username, count in results:
        print(f"  {username}: {count} post(s)")
    print()

    # Total views
    total_views = session.query(func.sum(Post.views)).scalar()
    print(f"Total views across all posts: {total_views}")
    print()

    print("--- Complex Filters ---\n")

    # Posts by Alice with > 100 views
    posts = session.query(Post).join(User).filter(
        User.username == 'alice',
        Post.views > 100
    ).all()

    print("Alice's posts with 100+ views:")
    for post in posts:
        print(f"  - {post.title} ({post.views} views)")
    print()


def demonstrate_best_practices(session):
    """
    ORM best practices
    """
    print("=" * 60)
    print("7. ORM Best Practices")
    print("=" * 60 + "\n")

    print("✅ DO:")
    print("  1. Use context managers for sessions")
    print("  2. Define relationships in models")
    print("  3. Use transactions (commit/rollback)")
    print("  4. Eager load related objects when needed")
    print("  5. Use indexes for frequently queried columns")
    print("  6. Validate data before committing")
    print("  7. Use enums for fixed choices")
    print("  8. Add __repr__ methods to models")
    print("  9. Use cascades appropriately")
    print(" 10. Handle exceptions properly")
    print()

    print("❌ DON'T:")
    print("  1. Query inside loops (N+1 problem)")
    print("  2. Forget to commit changes")
    print("  3. Leave sessions open")
    print("  4. Use select * queries")
    print("  5. Store sensitive data unencrypted")
    print("  6. Ignore database indexes")
    print("  7. Create circular relationships")
    print()

    print("--- Session Context Manager Pattern ---\n")

    print("```python")
    print("from contextlib import contextmanager")
    print()
    print("@contextmanager")
    print("def get_session():")
    print("    session = Session()")
    print("    try:")
    print("        yield session")
    print("        session.commit()")
    print("    except:")
    print("        session.rollback()")
    print("        raise")
    print("    finally:")
    print("        session.close()")
    print()
    print("# Usage:")
    print("with get_session() as session:")
    print("    user = session.query(User).first()")
    print("    # Work with user...")
    print("```")
    print()


def demonstrate_comparison():
    """
    Compare raw SQL vs ORM
    """
    print("=" * 60)
    print("8. Raw SQL vs ORM Comparison")
    print("=" * 60 + "\n")

    print("--- Creating a User ---\n")

    print("Raw SQL:")
    print("```sql")
    print("INSERT INTO users (username, email, full_name)")
    print("VALUES ('john', 'john@example.com', 'John Doe')")
    print("```")
    print()

    print("ORM (SQLAlchemy):")
    print("```python")
    print("user = User(")
    print("    username='john',")
    print("    email='john@example.com',")
    print("    full_name='John Doe'")
    print(")")
    print("session.add(user)")
    print("session.commit()")
    print("```")
    print()

    print("--- Querying Users ---\n")

    print("Raw SQL:")
    print("```sql")
    print("SELECT * FROM users WHERE is_active = 1")
    print("```")
    print()

    print("ORM (SQLAlchemy):")
    print("```python")
    print("users = session.query(User).filter(User.is_active == True).all()")
    print("```")
    print()

    print("--- Updating a User ---\n")

    print("Raw SQL:")
    print("```sql")
    print("UPDATE users SET full_name = 'John Updated' WHERE username = 'john'")
    print("```")
    print()

    print("ORM (SQLAlchemy):")
    print("```python")
    print("user = session.query(User).filter(User.username == 'john').first()")
    print("user.full_name = 'John Updated'")
    print("session.commit()")
    print("```")
    print()

    print("--- Benefits of ORM ---\n")
    print("✅ Python syntax (more readable)")
    print("✅ Type safety")
    print("✅ Automatic SQL generation")
    print("✅ Database-independent")
    print("✅ Built-in protection against SQL injection")
    print("✅ Relationship management")
    print("✅ Data validation")
    print()


def main():
    """Main function"""
    print("\n" + "=" * 60)
    print("SQLAlchemy ORM Tutorial")
    print("=" * 60 + "\n")

    # Clean slate
    db_path = Path("sample_databases/blog.db")
    if db_path.exists():
        db_path.unlink()

    # Setup
    engine, session = demonstrate_setup()

    # CRUD operations
    demonstrate_create_operations(session)
    demonstrate_read_operations(session)
    demonstrate_update_operations(session)
    demonstrate_delete_operations(session)

    # Advanced
    demonstrate_advanced_queries(session)
    demonstrate_best_practices(session)
    demonstrate_comparison()

    # Cleanup
    session.close()
    engine.dispose()

    print("=" * 60)
    print("SQLAlchemy ORM Complete!")
    print("=" * 60)
    print("\n💾 Database: sample_databases/blog.db")
    print("💡 The ORM made it much easier than raw SQL!")


if __name__ == "__main__":
    main()
