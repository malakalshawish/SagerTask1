"""
Environment Variables and Secrets Management
============================================
Learn how to securely manage API keys and sensitive data using:
- Environment variables
- .env files
- python-dotenv library
- Best security practices

NEVER hardcode credentials in your code!
"""

import os
from pathlib import Path
from dotenv import load_dotenv, find_dotenv
import sys


def demonstrate_os_environ():
    """
    Using os.environ to access environment variables
    """
    print("=" * 60)
    print("1. Using os.environ")
    print("=" * 60)

    print("\nWhat are environment variables?")
    print("- Variables set in your operating system")
    print("- Available to all processes")
    print("- Used for configuration and secrets")
    print("- Not stored in code")
    print()

    print("--- Accessing Environment Variables ---\n")

    # Method 1: Direct access (raises KeyError if not found)
    print("Method 1: os.environ['VARIABLE']")
    print("  - Raises KeyError if variable doesn't exist")
    print("  - Use when variable is required")
    try:
        home = os.environ['HOME']
        print(f"  Example: HOME = {home}")
    except KeyError:
        print("  Variable not found!")
    print()

    # Method 2: Using get() with default value (recommended)
    print("Method 2: os.environ.get('VARIABLE', 'default')")
    print("  - Returns default if variable doesn't exist")
    print("  - Safe method, won't crash")

    # Safe access with default
    api_key = os.environ.get('API_KEY', 'not_set')
    print(f"  Example: API_KEY = {api_key}")

    db_host = os.environ.get('DB_HOST', 'localhost')
    print(f"  Example: DB_HOST = {db_host}")
    print()

    # Method 3: Using getenv() (alternative)
    print("Method 3: os.getenv('VARIABLE', 'default')")
    print("  - Same as os.environ.get()")
    print("  - More concise")

    port = os.getenv('PORT', '8000')
    print(f"  Example: PORT = {port}")
    print()


def demonstrate_setting_env_vars():
    """
    Setting environment variables in code (for current process only)
    """
    print("=" * 60)
    print("2. Setting Environment Variables in Code")
    print("=" * 60)

    print("\nWarning: These changes only affect the current Python process!")
    print("They won't persist after the program exits.")
    print()

    # Set environment variable
    print("--- Setting Variables ---\n")

    os.environ['MY_APP_NAME'] = 'PythonAPILearning'
    os.environ['MY_APP_VERSION'] = '1.0.0'
    os.environ['DEBUG_MODE'] = 'true'

    print("Set variables:")
    print(f"  MY_APP_NAME = {os.environ['MY_APP_NAME']}")
    print(f"  MY_APP_VERSION = {os.environ['MY_APP_VERSION']}")
    print(f"  DEBUG_MODE = {os.environ['DEBUG_MODE']}")
    print()

    # Delete environment variable
    print("--- Deleting Variables ---\n")

    if 'DEBUG_MODE' in os.environ:
        del os.environ['DEBUG_MODE']
        print("Deleted DEBUG_MODE")

    # Verify it's gone
    debug = os.environ.get('DEBUG_MODE', 'not found')
    print(f"DEBUG_MODE after deletion: {debug}")
    print()


def demonstrate_dotenv_basics():
    """
    Using .env files with python-dotenv
    """
    print("=" * 60)
    print("3. Using .env Files (python-dotenv)")
    print("=" * 60)

    print("\nWhat is a .env file?")
    print("- Plain text file with key=value pairs")
    print("- Stores configuration and secrets")
    print("- Should be added to .gitignore")
    print("- Loaded at application startup")
    print()

    print("--- .env File Format ---\n")

    print("Example .env file content:")
    print("```")
    print("# API Configuration")
    print("API_KEY=abc123xyz789")
    print("API_SECRET=secret_value_here")
    print("")
    print("# Database Configuration")
    print("DB_HOST=localhost")
    print("DB_PORT=5432")
    print("DB_NAME=myapp")
    print("DB_USER=admin")
    print("DB_PASSWORD=secure_password")
    print("")
    print("# Application Settings")
    print("DEBUG=true")
    print("LOG_LEVEL=info")
    print("```")
    print()

    print("--- Loading .env File ---\n")

    # Find and load .env file
    env_path = find_dotenv()

    if env_path:
        print(f".env file found at: {env_path}")
        load_dotenv(env_path)
        print("Environment variables loaded!")
    else:
        print("No .env file found")
        print("Create one using the .env.example template")
    print()

    print("--- Accessing Loaded Variables ---\n")

    # Access variables loaded from .env
    api_key = os.getenv('API_KEY', 'not_set')
    api_secret = os.getenv('API_SECRET', 'not_set')
    db_host = os.getenv('DB_HOST', 'localhost')

    print(f"API_KEY: {api_key[:10]}..." if api_key != 'not_set' else "API_KEY: not_set")
    print(f"API_SECRET: {'*' * 10}" if api_secret != 'not_set' else "API_SECRET: not_set")
    print(f"DB_HOST: {db_host}")
    print()


def demonstrate_dotenv_advanced():
    """
    Advanced python-dotenv features
    """
    print("=" * 60)
    print("4. Advanced .env Features")
    print("=" * 60)

    print("\n--- Loading Specific .env File ---\n")

    # Load specific file
    env_example_path = Path(__file__).parent / '.env.example'

    if env_example_path.exists():
        print(f"Loading: {env_example_path}")
        load_dotenv(env_example_path, override=True)
        print("Loaded successfully!")
    else:
        print(f"File not found: {env_example_path}")
    print()

    print("--- Override Existing Variables ---\n")

    print("override=False (default):")
    print("  - Doesn't override existing env vars")
    print("  - System env vars take precedence")
    print()

    print("override=True:")
    print("  - Overrides existing env vars")
    print("  - .env file values take precedence")
    print()

    # Example
    os.environ['TEST_VAR'] = 'original_value'
    print(f"Before load: TEST_VAR = {os.environ['TEST_VAR']}")

    # Create temp .env content
    # load_dotenv(override=False)  # Won't change TEST_VAR
    print("After load_dotenv(override=False): TEST_VAR = original_value")

    # load_dotenv(override=True)  # Will change TEST_VAR
    print("After load_dotenv(override=True): TEST_VAR = (would be overridden)")
    print()

    print("--- Variable Interpolation ---\n")

    print(".env file can reference other variables:")
    print("```")
    print("BASE_URL=https://api.example.com")
    print("API_ENDPOINT=${BASE_URL}/v1/data")
    print("```")
    print()


def demonstrate_type_conversion():
    """
    Converting environment variables to appropriate types
    """
    print("=" * 60)
    print("5. Type Conversion for Environment Variables")
    print("=" * 60)

    print("\nEnvironment variables are always strings!")
    print("You need to convert them to appropriate types.")
    print()

    # Set some example variables
    os.environ['PORT'] = '8080'
    os.environ['DEBUG'] = 'true'
    os.environ['MAX_CONNECTIONS'] = '100'
    os.environ['TIMEOUT'] = '30.5'
    os.environ['FEATURES'] = 'auth,logging,caching'

    print("--- String to Integer ---\n")
    port_str = os.getenv('PORT', '3000')
    port = int(port_str)
    print(f"PORT (string): '{port_str}' (type: {type(port_str).__name__})")
    print(f"PORT (int): {port} (type: {type(port).__name__})")
    print()

    print("--- String to Boolean ---\n")
    debug_str = os.getenv('DEBUG', 'false')

    # Method 1: Simple comparison
    debug = debug_str.lower() == 'true'
    print(f"DEBUG (string): '{debug_str}'")
    print(f"DEBUG (bool): {debug} (type: {type(debug).__name__})")
    print()

    # Better boolean conversion function
    def str_to_bool(value: str) -> bool:
        """Convert string to boolean"""
        return value.lower() in ('true', '1', 'yes', 'on')

    debug_better = str_to_bool(debug_str)
    print(f"Using str_to_bool: {debug_better}")
    print()

    print("--- String to Float ---\n")
    timeout_str = os.getenv('TIMEOUT', '10.0')
    timeout = float(timeout_str)
    print(f"TIMEOUT (string): '{timeout_str}'")
    print(f"TIMEOUT (float): {timeout} (type: {type(timeout).__name__})")
    print()

    print("--- String to List ---\n")
    features_str = os.getenv('FEATURES', '')
    features = [f.strip() for f in features_str.split(',') if f.strip()]
    print(f"FEATURES (string): '{features_str}'")
    print(f"FEATURES (list): {features} (type: {type(features).__name__})")
    print()


def demonstrate_validation():
    """
    Validating environment variables
    """
    print("=" * 60)
    print("6. Validating Environment Variables")
    print("=" * 60)

    print("\nAlways validate required environment variables at startup!")
    print()

    def validate_env_vars():
        """
        Validate required environment variables
        """
        required_vars = [
            'API_KEY',
            'API_SECRET',
            'DB_HOST',
        ]

        missing_vars = []

        for var in required_vars:
            value = os.getenv(var)
            if not value:
                missing_vars.append(var)

        if missing_vars:
            print("❌ Missing required environment variables:")
            for var in missing_vars:
                print(f"   - {var}")
            print("\nPlease set these variables in your .env file")
            return False

        print("✅ All required environment variables are set")
        return True

    print("--- Validation Example ---\n")
    validate_env_vars()
    print()

    print("--- Custom Validation Function ---\n")

    def get_validated_env(
        name: str,
        required: bool = True,
        default: str = None,
        var_type: type = str,
        choices: list = None
    ):
        """
        Get and validate environment variable

        Args:
            name: Variable name
            required: Whether variable is required
            default: Default value if not set
            var_type: Expected type (str, int, bool, float)
            choices: List of allowed values

        Returns:
            Validated value

        Raises:
            ValueError: If validation fails
        """
        value = os.getenv(name, default)

        # Check if required
        if required and value is None:
            raise ValueError(f"Required environment variable '{name}' is not set")

        if value is None:
            return None

        # Type conversion
        try:
            if var_type == bool:
                value = value.lower() in ('true', '1', 'yes', 'on')
            elif var_type == int:
                value = int(value)
            elif var_type == float:
                value = float(value)
            # str doesn't need conversion
        except ValueError as e:
            raise ValueError(f"Environment variable '{name}' must be {var_type.__name__}: {e}")

        # Check choices
        if choices and value not in choices:
            raise ValueError(f"Environment variable '{name}' must be one of {choices}, got '{value}'")

        return value

    # Examples
    try:
        # This would work
        os.environ['LOG_LEVEL'] = 'info'
        log_level = get_validated_env('LOG_LEVEL', choices=['debug', 'info', 'warning', 'error'])
        print(f"✅ LOG_LEVEL validated: {log_level}")

        # This would raise an error (uncomment to test)
        # invalid_level = get_validated_env('LOG_LEVEL', choices=['debug', 'info'], default='invalid')

    except ValueError as e:
        print(f"❌ Validation error: {e}")
    print()


def demonstrate_security_best_practices():
    """
    Security best practices for environment variables
    """
    print("=" * 60)
    print("7. Security Best Practices")
    print("=" * 60)

    print("\n✅ DO:")
    print("  1. Use .env files for local development")
    print("  2. Add .env to .gitignore")
    print("  3. Provide .env.example with dummy values")
    print("  4. Use environment variables in production")
    print("  5. Use secrets management in production")
    print("     (AWS Secrets Manager, HashiCorp Vault, etc.)")
    print("  6. Rotate credentials regularly")
    print("  7. Use different credentials per environment")
    print("  8. Validate all environment variables at startup")
    print("  9. Log configuration (but not secrets!)")
    print("  10. Use minimum required permissions")
    print()

    print("❌ DON'T:")
    print("  1. Commit .env files to version control")
    print("  2. Hardcode credentials in source code")
    print("  3. Share .env files via email/chat")
    print("  4. Use production credentials in development")
    print("  5. Log sensitive environment variables")
    print("  6. Store credentials in plain text")
    print("  7. Use same credentials across projects")
    print("  8. Give unlimited access to credentials")
    print()

    print("--- .gitignore Example ---\n")
    print("```")
    print("# Environment variables")
    print(".env")
    print(".env.local")
    print(".env.*.local")
    print("*.env")
    print()
    print("# Except example file")
    print("!.env.example")
    print("```")
    print()

    print("--- Safe Logging Example ---\n")

    def log_configuration():
        """
        Log configuration safely (without exposing secrets)
        """
        print("Application Configuration:")
        print(f"  API URL: {os.getenv('API_URL', 'not_set')}")
        print(f"  Debug Mode: {os.getenv('DEBUG', 'false')}")
        print(f"  Log Level: {os.getenv('LOG_LEVEL', 'info')}")

        # NEVER log these!
        api_key = os.getenv('API_KEY')
        if api_key:
            print(f"  API Key: {'*' * 20} (set)")
        else:
            print(f"  API Key: (not set)")

    log_configuration()
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("Environment Variables and Secrets Management")
    print("=" * 60 + "\n")

    demonstrate_os_environ()
    demonstrate_setting_env_vars()
    demonstrate_dotenv_basics()
    demonstrate_dotenv_advanced()
    demonstrate_type_conversion()
    demonstrate_validation()
    demonstrate_security_best_practices()

    print("=" * 60)
    print("Environment Variables Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
