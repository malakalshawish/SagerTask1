"""
Quick Start - Test Your Setup
==============================
Run this script first to verify everything is working!

This script:
1. Tests that all dependencies are installed
2. Makes a simple API request
3. Parses JSON response
4. Confirms everything is set up correctly
"""

import sys


def check_dependencies():
    """Check if all required packages are installed"""
    print("=" * 60)
    print("Checking Dependencies")
    print("=" * 60 + "\n")

    required_packages = {
        'requests': 'HTTP requests library',
        'dotenv': 'Environment variables (.env files)',
        'json': 'JSON parsing (built-in)',
        'xml.etree.ElementTree': 'XML parsing (built-in)',
        'os': 'OS operations (built-in)',
    }

    missing_packages = []

    for package, description in required_packages.items():
        try:
            if package == 'dotenv':
                import dotenv
                print(f"✅ {package:25} - {description}")
            elif package == 'xml.etree.ElementTree':
                import xml.etree.ElementTree
                print(f"✅ {package:25} - {description}")
            else:
                __import__(package)
                print(f"✅ {package:25} - {description}")
        except ImportError:
            print(f"❌ {package:25} - {description} (NOT FOUND)")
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


def test_api_request():
    """Test a simple API request"""
    print("\n" + "=" * 60)
    print("Testing API Request")
    print("=" * 60 + "\n")

    try:
        import requests

        print("Making request to JSONPlaceholder API...")
        response = requests.get(
            'https://jsonplaceholder.typicode.com/posts/1',
            timeout=10
        )

        if response.status_code == 200:
            print(f"✅ Request successful! Status: {response.status_code}")

            # Parse JSON
            data = response.json()

            print("\n📄 Response Data:")
            print(f"  Post ID: {data['id']}")
            print(f"  Title: {data['title']}")
            print(f"  Body: {data['body'][:80]}...")
            print(f"  User ID: {data['userId']}")
            return True
        else:
            print(f"❌ Request failed with status: {response.status_code}")
            return False

    except ImportError:
        print("❌ requests library not installed")
        return False
    except requests.exceptions.Timeout:
        print("❌ Request timed out - check your internet connection")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - check your internet connection")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def test_json_parsing():
    """Test JSON parsing"""
    print("\n" + "=" * 60)
    print("Testing JSON Parsing")
    print("=" * 60 + "\n")

    try:
        import json

        # Test parsing JSON string
        json_string = '{"name": "Python", "version": "3.x", "topics": ["APIs", "Data Formats"]}'

        data = json.loads(json_string)
        print("✅ JSON parsing successful!")
        print(f"  Name: {data['name']}")
        print(f"  Version: {data['version']}")
        print(f"  Topics: {', '.join(data['topics'])}")
        return True

    except Exception as e:
        print(f"❌ JSON parsing error: {e}")
        return False


def test_sample_files():
    """Check if sample files exist"""
    print("\n" + "=" * 60)
    print("Checking Sample Files")
    print("=" * 60 + "\n")

    from pathlib import Path

    sample_files = {
        'books.json': 'Sample JSON data',
        'catalog.xml': 'Sample XML data'
    }

    all_found = True

    for filename, description in sample_files.items():
        file_path = Path(__file__).parent / 'sample_data' / filename

        if file_path.exists():
            print(f"✅ {filename:20} - {description}")
        else:
            print(f"❌ {filename:20} - {description} (NOT FOUND)")
            all_found = False

    print()

    if all_found:
        print("✅ All sample files are present!")
    else:
        print("❌ Some sample files are missing")

    return all_found


def test_environment():
    """Test environment variables"""
    print("\n" + "=" * 60)
    print("Testing Environment Variables")
    print("=" * 60 + "\n")

    try:
        import os
        from dotenv import load_dotenv

        # Try to load .env file
        load_dotenv()

        # Check for example variables
        api_key = os.getenv('API_KEY')

        if api_key:
            print(f"✅ Found API_KEY in environment")
            print(f"  Value: {api_key[:10]}... (hidden)")
        else:
            print("ℹ️  API_KEY not set (this is okay for demos)")
            print("  To use your own API keys, copy .env.example to .env")

        return True

    except Exception as e:
        print(f"⚠️  Environment setup warning: {e}")
        return True  # Not critical for demo


def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print("Next Steps")
    print("=" * 60 + "\n")

    print("🎉 Your setup is complete! Here's what to do next:\n")

    print("1. Read the README.md for comprehensive guide")
    print("   📖 Open: README.md")
    print()

    print("2. Follow the recommended learning path:")
    print("   📝 python 1_json_parsing.py          - JSON fundamentals")
    print("   📝 python 2_xml_parsing.py           - XML fundamentals")
    print("   📝 python 3_http_basics.py           - HTTP concepts")
    print("   📝 python 4_api_requests.py          - Making API calls")
    print("   📝 python 5_authentication.py        - API authentication")
    print("   📝 python 6_pagination_and_errors.py - Advanced topics")
    print("   📝 python 7_environment_variables.py - Managing secrets")
    print("   📝 python 8_comprehensive_example.py - Complete example")
    print()

    print("3. Set up your environment (optional):")
    print("   cp .env.example .env")
    print("   # Then edit .env with your actual API keys")
    print()

    print("4. Explore the sample_data/ directory")
    print("   - books.json - Sample JSON data")
    print("   - catalog.xml - Sample XML data")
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
    print("   - Practice with the exercises in README.md")
    print()


def main():
    """Main function to run all tests"""
    print("\n" + "=" * 70)
    print("QUICK START - SETUP VERIFICATION")
    print("Days 8-9: Working with APIs & Data Formats")
    print("=" * 70 + "\n")

    # Run all tests
    results = {
        'Dependencies': check_dependencies(),
        'API Request': test_api_request(),
        'JSON Parsing': test_json_parsing(),
        'Sample Files': test_sample_files(),
        'Environment': test_environment()
    }

    # Summary
    print("\n" + "=" * 60)
    print("Setup Summary")
    print("=" * 60 + "\n")

    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20} {status}")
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
        print("  2. Check internet connection")
        print("  3. Ensure all files are present")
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
