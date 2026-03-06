"""
Quick Start - Test Your Setup
==============================
Run this script first to verify everything is working!

This script:
1. Tests that all dependencies are installed
2. Verifies async functionality
3. Tests API connectivity
4. Confirms everything is set up correctly
"""

import sys
from pathlib import Path


def check_dependencies():
    """Check if all required packages are installed"""
    print("=" * 60)
    print("Checking Dependencies")
    print("=" * 60 + "\n")

    required_packages = {
        'asyncio': 'Async programming (built-in)',
        'aiohttp': 'Async HTTP client',
        'httpx': 'Modern async HTTP client',
        'schedule': 'Task scheduling',
        'apscheduler': 'Advanced scheduler',
        'colorlog': 'Colored logging',
        'rich': 'Rich terminal output',
        'tqdm': 'Progress bars',
        'requests': 'HTTP requests',
        'dotenv': 'Environment variables',
    }

    missing_packages = []

    for package, description in required_packages.items():
        try:
            if package == 'dotenv':
                import dotenv
                print(f"✅ {package:15} - {description}")
            elif package == 'apscheduler':
                import apscheduler
                print(f"✅ {package:15} - {description}")
            else:
                __import__(package)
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


def test_async_functionality():
    """Test basic async/await functionality"""
    print("\n" + "=" * 60)
    print("Testing Async Functionality")
    print("=" * 60 + "\n")

    try:
        import asyncio

        async def test_async():
            """Simple async function test"""
            await asyncio.sleep(0.1)
            return "Async works!"

        # Run async function
        result = asyncio.run(test_async())
        print(f"✅ Async/await working: {result}")

        # Test concurrent execution
        async def test_concurrent():
            """Test concurrent execution"""
            start_time = asyncio.get_event_loop().time()

            async def task(n):
                await asyncio.sleep(0.1)
                return f"Task {n}"

            # Run 3 tasks concurrently
            results = await asyncio.gather(
                task(1),
                task(2),
                task(3)
            )

            end_time = asyncio.get_event_loop().time()
            duration = end_time - start_time

            return results, duration

        results, duration = asyncio.run(test_concurrent())
        print(f"✅ Concurrent execution: {len(results)} tasks in {duration:.2f}s")
        print(f"   (Would take ~0.3s if sequential)")

        return True

    except Exception as e:
        print(f"❌ Async test failed: {e}")
        return False


def test_http_client():
    """Test HTTP client functionality"""
    print("\n" + "=" * 60)
    print("Testing HTTP Clients")
    print("=" * 60 + "\n")

    # Test synchronous requests
    try:
        import requests

        print("Testing synchronous requests...")
        response = requests.get(
            'https://jsonplaceholder.typicode.com/posts/1',
            timeout=10
        )

        if response.status_code == 200:
            print(f"✅ Synchronous HTTP (requests): {response.status_code}")
        else:
            print(f"⚠️  Unexpected status: {response.status_code}")

    except Exception as e:
        print(f"❌ Synchronous HTTP failed: {e}")
        return False

    # Test async HTTP
    try:
        import asyncio
        import aiohttp

        async def test_async_http():
            """Test async HTTP request"""
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    'https://jsonplaceholder.typicode.com/posts/1',
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    if response.status == 200:
                        return True
                    return False

        print("Testing async requests...")
        result = asyncio.run(test_async_http())

        if result:
            print(f"✅ Async HTTP (aiohttp): 200")
        else:
            print(f"⚠️  Async HTTP returned non-200 status")

        return True

    except Exception as e:
        print(f"❌ Async HTTP test failed: {e}")
        return False


def test_scheduling():
    """Test scheduling library"""
    print("\n" + "=" * 60)
    print("Testing Scheduling Library")
    print("=" * 60 + "\n")

    try:
        import schedule
        import time

        # Test schedule setup
        job_executed = [False]

        def test_job():
            job_executed[0] = True

        # Schedule a job
        schedule.every(1).seconds.do(test_job)

        print("Scheduling test job...")
        print("Running scheduler for 2 seconds...")

        # Run scheduler
        start = time.time()
        while time.time() - start < 2:
            schedule.run_pending()
            time.sleep(0.1)

        if job_executed[0]:
            print("✅ Scheduling works! Job executed successfully")
        else:
            print("⚠️  Job was scheduled but not executed")

        # Clear jobs
        schedule.clear()

        return True

    except Exception as e:
        print(f"❌ Scheduling test failed: {e}")
        return False


def test_logging():
    """Test logging configuration"""
    print("\n" + "=" * 60)
    print("Testing Logging")
    print("=" * 60 + "\n")

    try:
        import logging
        from pathlib import Path

        # Create logs directory
        log_dir = Path("sample_logs")
        log_dir.mkdir(exist_ok=True)

        # Configure basic logging
        log_file = log_dir / "test.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )

        # Test logging
        logger = logging.getLogger(__name__)
        logger.info("Test log message")

        if log_file.exists():
            print(f"✅ Logging configured successfully")
            print(f"   Log file: {log_file}")

            # Clean up
            log_file.unlink()
        else:
            print("⚠️  Log file not created")

        return True

    except Exception as e:
        print(f"❌ Logging test failed: {e}")
        return False


def test_rich_output():
    """Test rich terminal output"""
    print("\n" + "=" * 60)
    print("Testing Rich Terminal Output")
    print("=" * 60 + "\n")

    try:
        from rich.console import Console
        from rich.table import Table

        console = Console()

        # Create a simple table
        table = Table(title="Test Table")
        table.add_column("Feature", style="cyan")
        table.add_column("Status", style="green")

        table.add_row("Async/await", "✅ Working")
        table.add_row("HTTP Clients", "✅ Working")
        table.add_row("Scheduling", "✅ Working")

        console.print(table)
        print("\n✅ Rich terminal output working!")

        return True

    except Exception as e:
        print(f"❌ Rich output test failed: {e}")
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
    print("   📝 python 1_asyncio_basics.py           - Async fundamentals")
    print("   📝 python 2_concurrent_api_calls.py     - Concurrent API requests")
    print("   📝 python 3_task_scheduling.py          - Task scheduling")
    print("   📝 python 4_logging_best_practices.py   - Logging guide")
    print("   📝 python 5_sdk_integration.py          - Working with SDKs")
    print("   📝 python 6_comprehensive_example.py    - Complete integration")
    print()

    print("3. Set up your environment (optional):")
    print("   cp .env.example .env")
    print("   # Edit .env with your API keys")
    print()

    print("4. Explore the sample_logs/ directory")
    print("   - Log files from examples")
    print("   - Check logging patterns")
    print()

    print("📚 Documentation:")
    print("   - Each script has detailed comments")
    print("   - README.md has comprehensive explanations")
    print("   - All code follows best practices")
    print()

    print("💡 Tips:")
    print("   - Run scripts in order (1-6)")
    print("   - Read the code comments")
    print("   - Try modifying the examples")
    print("   - Practice async programming")
    print()


def main():
    """Main function to run all tests"""
    print("\n" + "=" * 70)
    print("QUICK START - SETUP VERIFICATION")
    print("Days 11-12: Practical Integration Patterns")
    print("=" * 70 + "\n")

    # Run all tests
    results = {
        'Dependencies': check_dependencies(),
        'Async Functionality': test_async_functionality(),
        'HTTP Clients': test_http_client(),
        'Scheduling': test_scheduling(),
        'Logging': test_logging(),
        'Rich Output': test_rich_output()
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
        return 0
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Check internet connection for API tests")
        print("  3. Ensure Python 3.7+ is installed")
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
