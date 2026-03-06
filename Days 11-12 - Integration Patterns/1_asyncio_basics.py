"""
Asyncio Basics - Asynchronous Programming in Python
===================================================
Learn the fundamentals of async/await and concurrent programming.

What is Asyncio?
- Write concurrent code using async/await syntax
- Single-threaded concurrent execution
- Perfect for I/O-bound operations (API calls, file I/O)
- Much more efficient than threading for many tasks

Key Concepts:
- Coroutines: Functions defined with async def
- await: Pause execution until result is ready
- Event Loop: Manages and executes coroutines
- Tasks: Scheduled coroutines running concurrently
"""

import asyncio
import time
from typing import List


def demonstrate_sync_vs_async():
    """
    Compare synchronous vs asynchronous execution
    """
    print("=" * 60)
    print("1. Synchronous vs Asynchronous")
    print("=" * 60 + "\n")

    print("--- Synchronous Execution ---\n")

    def sync_task(name: str, duration: float):
        """Synchronous task that blocks"""
        print(f"  Starting {name}...")
        time.sleep(duration)  # Blocks everything!
        print(f"  Finished {name}")
        return f"{name} done"

    start = time.time()
    results = []
    results.append(sync_task("Task 1", 1.0))
    results.append(sync_task("Task 2", 1.0))
    results.append(sync_task("Task 3", 1.0))
    elapsed = time.time() - start

    print(f"\n⏱️  Total time: {elapsed:.2f}s (sequential)")
    print(f"   Each task waited for the previous one to finish")
    print()

    print("--- Asynchronous Execution ---\n")

    async def async_task(name: str, duration: float):
        """Async task that doesn't block"""
        print(f"  Starting {name}...")
        await asyncio.sleep(duration)  # Yields control!
        print(f"  Finished {name}")
        return f"{name} done"

    async def run_async_tasks():
        """Run tasks concurrently"""
        # gather() runs tasks concurrently
        results = await asyncio.gather(
            async_task("Task 1", 1.0),
            async_task("Task 2", 1.0),
            async_task("Task 3", 1.0)
        )
        return results

    start = time.time()
    results = asyncio.run(run_async_tasks())
    elapsed = time.time() - start

    print(f"\n⏱️  Total time: {elapsed:.2f}s (concurrent)")
    print(f"   Tasks ran at the same time!")
    print(f"   🚀 Speed improvement: {3.0/elapsed:.1f}x faster")
    print()


def demonstrate_basic_coroutines():
    """
    Basic coroutine concepts
    """
    
    #coroutines are defined with async def and can be awaited
    #they allow for concurrent execution without blocking the event loop
    #awaiting multiple coroutines can be done sequentially (slower) or concurrently with asyncio.gather() (faster)
    #a function that can pause and resume
    
    print("=" * 60)
    print("2. Basic Coroutines")
    print("=" * 60 + "\n")

    print("--- Creating Coroutines ---\n")

    async def greet(name: str) -> str:
        """Simple coroutine"""
        await asyncio.sleep(0.1)  # Simulate async operation
        return f"Hello, {name}!"

    # Run single coroutine
    result = asyncio.run(greet("Alice"))
    print(f"Result: {result}")
    print()

    print("--- Awaiting Multiple Coroutines ---\n")

    async def fetch_data(source: str, delay: float) -> dict:
        """Simulate fetching data from a source"""
        print(f"  Fetching from {source}...")
        await asyncio.sleep(delay)
        return {"source": source, "data": f"Data from {source}"}

    async def main():
        # Sequential execution (slower)
        print("Sequential:")
        start = time.time()
        data1 = await fetch_data("API-1", 0.5)
        data2 = await fetch_data("API-2", 0.5)
        elapsed_seq = time.time() - start
        print(f"  Time: {elapsed_seq:.2f}s")
        print()

        # Concurrent execution (faster!)
        print("Concurrent:")
        start = time.time()
        data1, data2 = await asyncio.gather(
            fetch_data("API-1", 0.5),
            fetch_data("API-2", 0.5)
        )
        elapsed_con = time.time() - start
        print(f"  Time: {elapsed_con:.2f}s")
        print(f"  ⚡ {elapsed_seq/elapsed_con:.1f}x faster!")
        print()

    asyncio.run(main())


def demonstrate_gather():
    """
    asyncio.gather() - Run multiple coroutines concurrently
    """
    print("=" * 60)
    print("3. asyncio.gather() - Concurrent Execution")
    print("=" * 60 + "\n")

    async def download_file(file_id: int, size_mb: int) -> str:
        """Simulate downloading a file"""
        print(f"  📥 Downloading file {file_id} ({size_mb}MB)...")
        await asyncio.sleep(size_mb * 0.1)  # 0.1s per MB
        print(f"  ✅ File {file_id} complete!")
        return f"file_{file_id}.dat"

    async def download_all():
        """Download multiple files concurrently"""
        # gather() waits for all coroutines to complete
        files = await asyncio.gather(
            download_file(1, 10),
            download_file(2, 5),
            download_file(3, 8),
            download_file(4, 3)
        )
        return files

    start = time.time()
    files = asyncio.run(download_all())
    elapsed = time.time() - start

    print(f"\n✅ Downloaded {len(files)} files in {elapsed:.2f}s")
    print(f"   Files: {files}")
    print(f"   Sequential would take: ~2.6s")
    print()

    print("--- gather() with Error Handling ---\n")

    async def risky_task(n: int):
        """Task that might fail"""
        await asyncio.sleep(0.1)
        if n == 3:
            raise ValueError(f"Task {n} failed!")
        return f"Task {n} success"

    async def safe_gather():
        """Handle errors in gather()"""
        try:
            results = await asyncio.gather(
                risky_task(1),
                risky_task(2),
                risky_task(3),  # This will fail!
                risky_task(4),
                return_exceptions=True  # Don't stop on error
            )
            return results
        except Exception as e:
            return [str(e)]

    results = asyncio.run(safe_gather())
    print("Results with return_exceptions=True:")
    for i, result in enumerate(results, 1):
        if isinstance(result, Exception):
            print(f"  Task {i}: ❌ {result}")
        else:
            print(f"  Task {i}: ✅ {result}")
    print()


def demonstrate_tasks():
    """
    asyncio.Task - Scheduled coroutines
    """
    print("=" * 60)
    print("4. asyncio.Task - Managing Concurrent Work")
    print("=" * 60 + "\n")

    async def process_item(item: str, duration: float) -> str:
        """Process an item"""
        print(f"  🔄 Processing {item}...")
        await asyncio.sleep(duration)
        print(f"  ✅ {item} processed")
        return f"Processed {item}"

    async def create_tasks():
        """Create and manage tasks"""
        # Create tasks (starts execution immediately!)
        task1 = asyncio.create_task(process_item("Item-A", 0.5))
        task2 = asyncio.create_task(process_item("Item-B", 0.3))
        task3 = asyncio.create_task(process_item("Item-C", 0.7))
        #asyncio.create_task() schedules the coroutine to run in the background and returns a Task object immediately

        print("Tasks created (running in background)...\n")

        # Do other work while tasks run
        await asyncio.sleep(0.2)
        print("  ℹ️  Doing other work while tasks run...")
        await asyncio.sleep(0.2)

        # Wait for all tasks to complete
        results = await asyncio.gather(task1, task2, task3)
        return results

    start = time.time()
    results = asyncio.run(create_tasks())
    elapsed = time.time() - start

    print(f"\n✅ All tasks completed in {elapsed:.2f}s")
    print()

    print("--- Cancelling Tasks ---\n")

    async def long_task():
        """Task that takes a while"""
        try:
            print("  Long task started...")
            await asyncio.sleep(5)
            return "Completed"
        except asyncio.CancelledError:
            print("  Task was cancelled!")
            raise

    async def cancel_demo():
        """Demonstrate task cancellation"""
        task = asyncio.create_task(long_task())

        # Wait a bit
        await asyncio.sleep(0.5)

        # Cancel the task
        task.cancel()

        try:
            await task
        except asyncio.CancelledError:
            print("  ✅ Handled cancellation")

    asyncio.run(cancel_demo())
    print()


def demonstrate_timeouts():
    """
    Timeouts and wait operations
    """
    print("=" * 60)
    print("5. Timeouts and Wait Operations")
    print("=" * 60 + "\n")

    print("--- wait_for() with Timeout ---\n")

    async def slow_operation():
        """Operation that takes too long"""
        print("  Starting slow operation...")
        await asyncio.sleep(3)
        return "Success"

    async def timeout_demo():
        """Demonstrate timeout"""
        try:
            result = await asyncio.wait_for(
                slow_operation(),
                timeout=1.0  # Only wait 1 second
            )
            return result
        except asyncio.TimeoutError:
            print("  ❌ Operation timed out!")
            return None

    result = asyncio.run(timeout_demo())
    print()

    print("--- wait() with Multiple Tasks ---\n")

    async def task_with_duration(name: str, duration: float):
        """Task with specific duration"""
        await asyncio.sleep(duration)
        return f"{name} done"

    async def wait_demo():
        """Wait for first task to complete"""
        task1 = asyncio.create_task(task_with_duration("Fast", 0.5))
        task2 = asyncio.create_task(task_with_duration("Medium", 1.0))
        task3 = asyncio.create_task(task_with_duration("Slow", 2.0))

        # Wait for first task to complete
        done, pending = await asyncio.wait(
            [task1, task2, task3],
            return_when=asyncio.FIRST_COMPLETED
        )

        print(f"  ✅ {len(done)} task(s) completed")
        print(f"  ⏳ {len(pending)} task(s) still running")

        # Cancel pending tasks
        for task in pending:
            task.cancel()

    asyncio.run(wait_demo())
    print()


def demonstrate_async_comprehensions():
    """
    Async comprehensions and generators
    """
    print("=" * 60)
    print("6. Async Comprehensions")
    print("=" * 60 + "\n")

    async def fetch_number(n: int) -> int:
        """Async function to fetch a number"""
        await asyncio.sleep(0.1)
        return n * 2

    async def comprehension_demo():
        """Demonstrate async comprehension"""
        # Async list comprehension
        numbers = [1, 2, 3, 4, 5]
        results = [await fetch_number(n) for n in numbers]

        print(f"Sequential results: {results}")

        # Concurrent version (much faster!)
        results = await asyncio.gather(
            *[fetch_number(n) for n in numbers]
        )

        print(f"Concurrent results: {results}")

    asyncio.run(comprehension_demo())
    print()


def demonstrate_best_practices():
    """
    Async programming best practices
    """
    print("=" * 60)
    print("7. Best Practices")
    print("=" * 60 + "\n")

    print("✅ DO:")
    print("  1. Use async/await for I/O-bound operations")
    print("  2. Use asyncio.gather() for concurrent tasks")
    print("  3. Set timeouts for external operations")
    print("  4. Handle CancelledError properly")
    print("  5. Use asyncio.create_task() for background work")
    print("  6. Close resources properly (use async with)")
    print("  7. Use asyncio.run() for entry point")
    print("  8. Avoid blocking calls in async functions")
    print("  9. Use async libraries (aiohttp, not requests)")
    print(" 10. Test async code thoroughly")
    print()

    print("❌ DON'T:")
    print("  1. Use async for CPU-bound operations (use multiprocessing)")
    print("  2. Mix sync and async code carelessly")
    print("  3. Use time.sleep() in async functions (use asyncio.sleep)")
    print("  4. Forget to await coroutines")
    print("  5. Create too many concurrent tasks (use semaphores)")
    print("  6. Ignore exceptions in gather()")
    print("  7. Use sync libraries in async functions")
    print()

    print("--- Good vs Bad Examples ---\n")

    print("❌ BAD - Blocking call in async function:")
    print("```python")
    print("async def bad_example():")
    print("    time.sleep(1)  # BLOCKS THE EVENT LOOP!")
    print("    return 'Done'")
    print("```")
    print()

    print("✅ GOOD - Proper async sleep:")
    print("```python")
    print("async def good_example():")
    print("    await asyncio.sleep(1)  # Yields control")
    print("    return 'Done'")
    print("```")
    print()

    print("❌ BAD - Not awaiting coroutine:")
    print("```python")
    print("async def bad():")
    print("    result = async_function()  # Missing await!")
    print("```")
    print()

    print("✅ GOOD - Properly awaiting:")
    print("```python")
    print("async def good():")
    print("    result = await async_function()  # Correct!")
    print("```")
    print()


def demonstrate_practical_example():
    """
    Practical example: Concurrent data processing
    """
    print("=" * 60)
    print("8. Practical Example - Concurrent Data Processing")
    print("=" * 60 + "\n")

    async def process_user(user_id: int) -> dict:
        """Process user data"""
        # Simulate API calls
        await asyncio.sleep(0.2)  # Fetch user
        await asyncio.sleep(0.1)  # Fetch user posts
        await asyncio.sleep(0.1)  # Fetch user comments

        return {
            "user_id": user_id,
            "posts": 10,
            "comments": 25,
            "status": "processed"
        }

    async def process_users_sequential(user_ids: List[int]):
        """Process users sequentially"""
        print("Processing users sequentially...")
        start = time.time()

        results = []
        for user_id in user_ids:
            result = await process_user(user_id)
            results.append(result)
            print(f"  ✅ User {user_id} processed")

        elapsed = time.time() - start
        return results, elapsed

    async def process_users_concurrent(user_ids: List[int]):
        """Process users concurrently"""
        print("\nProcessing users concurrently...")
        start = time.time()

        results = await asyncio.gather(
            *[process_user(user_id) for user_id in user_ids]
        )

        elapsed = time.time() - start
        for user_id in user_ids:
            print(f"  ✅ User {user_id} processed")

        return results, elapsed

    async def main():
        """Main processing function"""
        user_ids = [1, 2, 3, 4, 5]

        # Sequential
        results_seq, time_seq = await process_users_sequential(user_ids)

        # Concurrent
        results_con, time_con = await process_users_concurrent(user_ids)

        print(f"\n📊 Performance Comparison:")
        print(f"   Sequential: {time_seq:.2f}s")
        print(f"   Concurrent: {time_con:.2f}s")
        print(f"   🚀 Speedup: {time_seq/time_con:.1f}x faster!")

    asyncio.run(main())
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("Asyncio Basics - Asynchronous Programming")
    print("=" * 60 + "\n")

    demonstrate_sync_vs_async()
    demonstrate_basic_coroutines()
    demonstrate_gather()
    demonstrate_tasks()
    demonstrate_timeouts()
    demonstrate_async_comprehensions()
    demonstrate_best_practices()
    demonstrate_practical_example()

    print("=" * 60)
    print("Asyncio Basics Complete!")
    print("=" * 60)
    print("\n💡 Key Takeaways:")
    print("   - async/await enables concurrent execution")
    print("   - Perfect for I/O-bound operations")
    print("   - Use asyncio.gather() for concurrent tasks")
    print("   - Always await coroutines")
    print("   - Set timeouts for external operations")


if __name__ == "__main__":
    main()
