"""
API Authentication in Python
=============================
Different methods to authenticate API requests:
1. API Keys (in headers or query parameters)
2. Bearer Tokens (JWT, OAuth)
3. Basic Authentication
4. OAuth 2.0

Best Practices:
- NEVER hardcode credentials in code
- Use environment variables (.env files)
- Keep credentials secure
- Rotate keys regularly
"""

import requests
import os
from dotenv import load_dotenv
import base64

# Load environment variables from .env file
#what is dotenv? The python-dotenv library allows you to read key-value pairs from a .env file and set them as 
#environment variables. This is a common practice for managing sensitive information like API keys, database 
#credentials, and other configuration settings without hardcoding them in your source code.
load_dotenv()


def demonstrate_api_key_in_header():
    """
    API Key Authentication in Header
    Most common method - API key sent in request header
    """
    print("=" * 60)
    print("1. API Key in Header")
    print("=" * 60)

    print("\nHow it works:")
    print("- API provider gives you an API key")
    print("- Send key in request header")
    print("- Common header names: 'X-API-Key', 'api-key', 'apikey'")
    print()

    # Example: Weather API (simulated)
    print("--- Example: Simulated Weather API ---")

    # In real scenario, get from environment variable
    api_key = os.getenv('API_KEY', 'demo_api_key_12345') 

    headers = {
        'X-API-Key': api_key,
        'Content-Type': 'application/json'
    }

    # Simulated request (would be real API URL)
    print(f"Headers sent:")
    print(f"  X-API-Key: {api_key[:10]}..." if len(api_key) > 10 else f"  X-API-Key: {api_key}")
    print(f"  Content-Type: application/json")
    print()

    # Example with real public API (no key needed, but showing structure)
    print("--- Real Example: JSONPlaceholder (no auth needed) ---")
    try:
        response = requests.get(
            'https://jsonplaceholder.typicode.com/posts/1',
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            print(f"Success! Status: {response.status_code}")
            data = response.json()
            print(f"Data: {data['title']}")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    print()


def demonstrate_api_key_in_query():
    """
    API Key Authentication in Query Parameters
    Less secure but still used by some APIs
    """
    print("=" * 60)
    print("2. API Key in Query Parameters")
    print("=" * 60)

    print("\nHow it works:")
    print("- API key passed as URL parameter")
    print("- Format: ?api_key=YOUR_KEY or ?apikey=YOUR_KEY")
    print("- Less secure (visible in URL/logs)")
    print()

    api_key = os.getenv('API_KEY', 'demo_api_key_12345')

    # Method 1: In URL directly
    print("--- Method 1: Key in URL ---")
    url = f"https://api.example.com/data?api_key={api_key}"
    print(f"URL: https://api.example.com/data?api_key={api_key[:10]}...")
    print()

    # Method 2: Using params dictionary (preferred)
    print("--- Method 2: Using params dictionary (Recommended) ---")
    params = {
        'api_key': api_key,
        'limit': 10
    }
    print(f"Params: {params}")
    print("This is safer as requests library handles encoding")
    print()

#what are bearer tokens? Bearer tokens are a type of access token that are used in authentication systems, 
#particularly in the context of OAuth 2.0. They are called "bearer" tokens because the client must "bear" the 
#token to access protected resources. The token is typically a string that represents the authorization granted 
#to the client, and it is included in the HTTP request header when making API calls to access protected resources. 
#The server validates the token and grants access if it is valid and has the necessary permissions.
def demonstrate_bearer_token():
    """
    Bearer Token Authentication (JWT, OAuth)
    Modern authentication method used by many APIs
    """
    print("=" * 60)
    print("3. Bearer Token Authentication")
    print("=" * 60)

    print("\nHow it works:")
    print("- Get token from authentication endpoint")
    print("- Include token in Authorization header")
    print("- Format: Authorization: Bearer <token>")
    print("- Commonly used with JWT (JSON Web Tokens)")
    print()

    # Simulated bearer token
    bearer_token = os.getenv('BEARER_TOKEN', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...')

    print("--- Example: GitHub API ---")
    headers = {
        'Authorization': f'Bearer {bearer_token}',
        'Accept': 'application/vnd.github.v3+json'
    }

    print(f"Headers sent:")
    print(f"  Authorization: Bearer {bearer_token[:20]}...")
    print(f"  Accept: application/vnd.github.v3+json")
    print()

    # Real example (works without auth but shows structure)
    print("--- Testing with Public GitHub API ---")
    try:
        # GitHub API - getting user info (public endpoint)
        response = requests.get(
            'https://api.github.com/users/github',
            headers={'Accept': 'application/vnd.github.v3+json'},
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()
            print(f"Success! Got user: {data['login']}")
            print(f"Name: {data.get('name', 'N/A')}")
            print(f"Public Repos: {data['public_repos']}")
        else:
            print(f"Status: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    print()


def demonstrate_basic_authentication():
    """
    Basic Authentication
    Username and password encoded in base64
    """
    print("=" * 60)
    print("4. Basic Authentication")
    print("=" * 60)

    print("\nHow it works:")
    print("- Username and password combined as username:password")
    print("- Encoded in base64")
    print("- Sent in Authorization header")
    print("- Format: Authorization: Basic <base64_encoded_credentials>")
    print()

    username = "demo_user"
    password = "demo_password"

    # Method 1: Manual base64 encoding
    print("--- Method 1: Manual Encoding ---")
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()

    headers = {
        'Authorization': f'Basic {encoded_credentials}'
    }

    print(f"Credentials: {username}:{'*' * len(password)}")
    print(f"Encoded: {encoded_credentials}")
    print(f"Header: Authorization: Basic {encoded_credentials}")
    print()

    # Method 2: Using requests built-in auth (Recommended)
    print("--- Method 2: Using requests.auth (Recommended) ---")
    from requests.auth import HTTPBasicAuth

    auth = HTTPBasicAuth(username, password) 
    #what this function does is it automatically encodes the username and password in base64 and sets the appropriate 
    #Authorization header when making requests. This is a convenient and secure way to handle basic authentication 
    #without manually encoding credentials.
    #an authorization header is an HTTP header that is used to provide credentials for authenticating a user agent with a server.
    #a header is a key-value pair sent in an HTTP request or response that provides additional information about the request or response.
    print(f"Using HTTPBasicAuth with username: {username}")
    print("requests library handles encoding automatically")

    # Example usage (would work with real API)
    # response = requests.get('https://api.example.com/data', auth=auth) #returns a response object with the result of the API call, which can be used to check the status code, access the response data, etc.
    print()


def demonstrate_oauth2_flow():
    """
    OAuth 2.0 Authentication Flow
    Explanation and example structure
    """
    print("=" * 60)
    print("5. OAuth 2.0 Authentication Flow")
    print("=" * 60)

    print("\nOAuth 2.0 Flow (Simplified):")
    print("1. User authorizes your application")
    print("2. You receive an authorization code")
    print("3. Exchange code for access token")
    print("4. Use access token in API requests")
    print("5. Refresh token when expired")
    print()

    print("--- Step 1: Get Authorization Code ---")
    print("User is redirected to authorization URL:")
    #authorization url is the URL that a user is directed to in order to grant permission for an application to access their resources on another service. 
    #It typically includes parameters such as the client ID, redirect URI, response type, and scope of access being requested. 
    #The user interacts with this page to authorize the application, and upon successful authorization, they are redirected back to the specified 
    #redirect URI with an authorization code that can be exchanged for an access token.
    #what is uri? A URI (Uniform Resource Identifier) is a string of characters that identifies a specific resource on the internet. 
    #It is a generalization of URLs (Uniform Resource Locators) and URNs (Uniform Resource Names). A URI can be used to identify anything, such as a web page, 
    #an email address, or a file. In the context of APIs and authentication, a redirect URI is the URL to which the user will be redirected after they have authorized 
    #an application to access their resources. This URI is specified by the application during the OAuth 2.0 authorization process and must match one of the URIs registered with 
    #the API provider for security reasons.
    #how is it different from url? A URL (Uniform Resource Locator) is a specific type of URI that not only identifies a resource but also provides a means to locate it on the internet. 
    #In other words, all URLs are URIs, but not all URIs are URLs. A URI can be a URL, a URN (Uniform Resource Name), or any other identifier
    client_id = os.getenv('CLIENT_ID', 'your_client_id')
    auth_url = (
        f"https://oauth.example.com/authorize?"
        f"client_id={client_id}&"
        f"redirect_uri=https://yourapp.com/callback&"
        f"response_type=code&"
        f"scope=read write"
    )
    print(f"URL: {auth_url}")
    print()

    print("--- Step 2: Exchange Code for Token ---")
    print("After user authorizes, exchange code for access token:")

    # Simulated token exchange
    token_endpoint = "https://oauth.example.com/token"
    token_data = {
        'grant_type': 'authorization_code',
        'code': 'received_auth_code',
        'client_id': client_id,
        'client_secret': os.getenv('CLIENT_SECRET', 'your_client_secret'),
        'redirect_uri': 'https://yourapp.com/callback'
    }

    print(f"POST to: {token_endpoint}")
    print(f"Data: {token_data}")
    print()

    # Simulated response
    print("--- Step 3: Receive Tokens ---")
    simulated_response = {
        'access_token': 'eyJhbGciOiJIUzI1NiIs...',
        'token_type': 'Bearer',
        'expires_in': 3600,
        'refresh_token': 'refresh_token_here',
        'scope': 'read write'
    }
    print(f"Response: {simulated_response}")
    print()

    print("--- Step 4: Use Access Token ---")
    access_token = simulated_response['access_token']
    headers = {
        'Authorization': f"Bearer {access_token}"
    }
    print(f"Headers: {headers}")
    print("Use this token in subsequent API requests")
    print()


def demonstrate_authentication_errors():
    """
    Common authentication errors and how to handle them
    """
    print("=" * 60)
    print("6. Handling Authentication Errors")
    print("=" * 60)

    print("\nCommon Authentication Status Codes:\n")

    print("--- 401 Unauthorized ---")
    print("Meaning: Missing or invalid credentials")
    print("Solutions:")
    print("  - Check if API key/token is correct")
    print("  - Verify credentials haven't expired")
    print("  - Ensure proper authentication header format")
    print()

    print("--- 403 Forbidden ---")
    print("Meaning: Valid credentials but insufficient permissions")
    print("Solutions:")
    print("  - Check API permissions/scopes")
    print("  - Verify account has access to resource")
    print("  - Contact API provider about access")
    print()

    print("--- Example: Handling Auth Errors ---")

    def make_authenticated_request(url: str, api_key: str):
        """
        Make API request with authentication error handling
        """
        headers = {'X-API-Key': api_key}

        try:
            response = requests.get(url, headers=headers, timeout=10)

            if response.status_code == 200:
                return response.json()
            elif response.status_code == 401:
                print("Error: Invalid or missing API key")
                return None
            elif response.status_code == 403:
                print("Error: API key valid but lacks permissions")
                return None
            else:
                print(f"Error: Status code {response.status_code}")
                return None

        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            return None

    # Test with public API
    result = make_authenticated_request(
        'https://jsonplaceholder.typicode.com/posts/1',
        'demo_key'
    )
    if result:
        print(f"Success! Got: {result['title']}")
    print()


def demonstrate_secure_practices():
    """
    Security best practices for API authentication
    """
    print("=" * 60)
    print("7. Security Best Practices")
    print("=" * 60)

    print("\n✅ DO:")
    print("  1. Use environment variables for credentials")
    print("  2. Use .env files (add to .gitignore)")
    print("  3. Use HTTPS (not HTTP) for API calls")
    print("  4. Rotate API keys regularly")
    print("  5. Use minimal required permissions/scopes")
    print("  6. Store tokens securely (encrypted)")
    print("  7. Implement token refresh logic")
    print("  8. Use secrets management tools in production")
    print()

    #secrets management tools are software solutions designed to securely store, manage, and access sensitive information such as API keys, passwords, certificates, and other credentials.
    #for example, HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, and Google Cloud Secret Manager are popular secrets management tools that provide features like encryption, access control, auditing, and secure retrieval of secrets for applications and services.

    print("❌ DON'T:")
    print("  1. Hardcode credentials in source code")
    print("  2. Commit .env files to version control")
    print("  3. Share API keys in public repositories")
    print("  4. Log full API keys")
    print("  5. Use HTTP for sensitive data")
    print("  6. Store credentials in plain text files")
    print("  7. Use same key across multiple projects")
    print()

    print("--- Example: Loading from Environment ---")
    print("\nIn your code:")
    print("```python")
    print("import os")
    print("from dotenv import load_dotenv")
    print("")
    print("load_dotenv()  # Load from .env file")
    print("")
    print("API_KEY = os.getenv('API_KEY')")
    print("if not API_KEY:")
    print("    raise ValueError('API_KEY not found in environment')")
    print("```")
    print()

    print("In your .env file:")
    print("```")
    print("API_KEY=your_actual_api_key_here")
    print("API_SECRET=your_secret_here")
    print("```")
    print()

    print("In your .gitignore:")
    print("```")
    print(".env")
    print("*.env")
    print("```")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("API Authentication Demonstration")
    print("=" * 60 + "\n")

    demonstrate_api_key_in_header()
    demonstrate_api_key_in_query()
    demonstrate_bearer_token()
    demonstrate_basic_authentication()
    demonstrate_oauth2_flow()
    demonstrate_authentication_errors()
    demonstrate_secure_practices()

    print("=" * 60)
    print("API Authentication Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
