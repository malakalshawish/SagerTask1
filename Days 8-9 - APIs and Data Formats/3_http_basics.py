"""
HTTP Basics in Python
=====================
Understanding HTTP (HyperText Transfer Protocol) fundamentals:
- HTTP Methods (GET, POST, PUT, DELETE, PATCH, etc.)
- Status Codes (200, 404, 500, etc.)
- Headers (Content-Type, Authorization, etc.)
- Request/Response cycle

This script demonstrates these concepts using the requests library.
"""

#requests is a popular Python library for making HTTP requests. 
#It provides an easy-to-use interface for sending HTTP requests and handling responses.
import requests
import json

def demonstrate_http_methods():
    """Demonstrate different HTTP methods"""
    print("=" * 60)
    print("1. HTTP Methods")
    print("=" * 60)

    # Using JSONPlaceholder - a free fake API for testing
    #what this sends to the server is determined by the HTTP method used.
    #it sends a GET request to the specified URL, which is used to retrieve data from the server.
    #The server processes this request and returns a response containing the requested data.
    base_url = "https://jsonplaceholder.typicode.com"

    print("\n--- GET Request ---")
    print("Purpose: Retrieve data from the server")
    # GET - Retrieve data
    #data is retrieved using the function requests.get() which sends a GET request to the specified URL and returns a response object containing the server's response to the request.
    response = requests.get(f"{base_url}/posts/1")
    print(f"Request: GET {base_url}/posts/1")
    print(f"Status Code: {response.status_code}") #status_code comes from the response object and indicates the HTTP status code returned by the server.
    print(f"Response Data: {json.dumps(response.json(), indent=2)}") #json.dumps() is a function that converts a Python object into a JSON-formatted string.

    print("\n--- POST Request ---")
    print("Purpose: Create new data on the server")
    # POST - Create new resource
    new_post = {
        "title": "My New Post",
        "body": "This is the content of my post",
        "userId": 1
    }
    response = requests.post(f"{base_url}/posts", json=new_post)
    print(f"Request: POST {base_url}/posts")
    print(f"Payload: {json.dumps(new_post, indent=2)}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Data: {json.dumps(response.json(), indent=2)}")

    print("\n--- PUT Request ---")
    print("Purpose: Update/Replace entire resource")
    # PUT - Update entire resource
    updated_post = {
        "id": 1,
        "title": "Updated Title",
        "body": "Updated content",
        "userId": 1
    }
    response = requests.put(f"{base_url}/posts/1", json=updated_post)
    print(f"Request: PUT {base_url}/posts/1")
    print(f"Payload: {json.dumps(updated_post, indent=2)}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Data: {json.dumps(response.json(), indent=2)}")

    print("\n--- PATCH Request ---")
    print("Purpose: Partially update a resource")
    # PATCH - Partially update resource
    partial_update = {
        "title": "Partially Updated Title"
    }
    response = requests.patch(f"{base_url}/posts/1", json=partial_update)
    print(f"Request: PATCH {base_url}/posts/1")
    print(f"Payload: {json.dumps(partial_update, indent=2)}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Data: {json.dumps(response.json(), indent=2)}")

    print("\n--- DELETE Request ---")
    print("Purpose: Delete a resource")
    # DELETE - Remove resource
    response = requests.delete(f"{base_url}/posts/1")
    print(f"Request: DELETE {base_url}/posts/1")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text if response.text else 'Empty (Success)'}")
    print()


def demonstrate_status_codes():
    """Explain HTTP status codes with examples"""
    print("=" * 60)
    print("2. HTTP Status Codes")
    print("=" * 60)

    base_url = "https://jsonplaceholder.typicode.com"

    # Status code categories
    print("\nHTTP Status Code Categories:")
    print("  1xx - Informational: Request received, continuing process")
    print("  2xx - Success: Request successfully received, understood, and accepted")
    print("  3xx - Redirection: Further action needed to complete request")
    print("  4xx - Client Error: Request contains bad syntax or cannot be fulfilled")
    print("  5xx - Server Error: Server failed to fulfill valid request")
    print()

    # Common status codes
    print("Common Status Codes:\n")

    # 200 OK
    print("--- 200 OK ---")
    print("Meaning: Request succeeded")
    response = requests.get(f"{base_url}/posts/1")
    print(f"Example: GET request to {base_url}/posts/1")
    print(f"Status Code: {response.status_code} - {response.reason}")
    print()

    # 201 Created
    print("--- 201 Created ---")
    print("Meaning: Resource successfully created")
    response = requests.post(f"{base_url}/posts", json={"title": "Test", "userId": 1})
    print(f"Example: POST request creating new resource")
    print(f"Status Code: {response.status_code} - {response.reason}")
    print()

    # 404 Not Found
    print("--- 404 Not Found ---")
    print("Meaning: Resource doesn't exist")
    response = requests.get(f"{base_url}/posts/99999")
    print(f"Example: GET request for non-existent resource")
    print(f"Status Code: {response.status_code} - {response.reason}")
    print()

    # 400 Bad Request (simulated example)
    print("--- 400 Bad Request ---")
    print("Meaning: Invalid request syntax or parameters")
    print("Example: Sending malformed data to API")
    print()

    # 401 Unauthorized (simulated example)
    print("--- 401 Unauthorized ---")
    print("Meaning: Authentication required or failed")
    print("Example: Accessing protected resource without credentials")
    print()

    # 403 Forbidden (simulated example)
    print("--- 403 Forbidden ---")
    print("Meaning: Server understood but refuses to authorize")
    print("Example: Accessing resource without proper permissions")
    print()

    # 500 Internal Server Error (simulated example)
    print("--- 500 Internal Server Error ---")
    print("Meaning: Server encountered unexpected condition")
    print("Example: Server-side bug or crash")
    print()

    # 503 Service Unavailable (simulated example)
    print("--- 503 Service Unavailable ---")
    print("Meaning: Server temporarily unable to handle request")
    print("Example: Server overloaded or under maintenance")
    print()


def demonstrate_headers():
    """Demonstrate HTTP headers in requests and responses"""
    print("=" * 60)
    print("3. HTTP Headers")
    print("=" * 60)

    base_url = "https://jsonplaceholder.typicode.com"

    print("\nWhat are Headers?")
    print("Headers provide additional information about the request or response")
    print()

    # Request headers
    print("--- Request Headers ---")
    custom_headers = {
        "User-Agent": "Python-Requests/Learning",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "X-Custom-Header": "CustomValue"
    }

    response = requests.get(f"{base_url}/posts/1", headers=custom_headers)

    print("Sent these headers:")
    for key, value in custom_headers.items():
        print(f"  {key}: {value}")
    print()

    # Response headers
    print("--- Response Headers ---")
    print("Received these headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}")
    print()

    # Common headers explained
    print("--- Common Header Types ---\n")

    print("1. Content-Type:")
    print("   Indicates media type of the resource/data")
    print("   Examples: application/json, text/html, image/png")
    print(f"   This response: {response.headers.get('Content-Type')}")
    print()

    print("2. Content-Length:")
    print("   Size of response body in bytes")
    print(f"   This response: {response.headers.get('Content-Length')} bytes")
    print()

    print("3. Authorization:")
    print("   Contains credentials for authentication")
    print("   Examples: Bearer <token>, Basic <credentials>")
    print()

    print("4. User-Agent:")
    print("   Identifies the client making the request")
    print("   Example: Mozilla/5.0, Python-Requests/2.28")
    print()

    print("5. Accept:")
    print("   Media types acceptable for the response")
    print("   Example: application/json, text/html")
    print()

    print("6. Cache-Control:")
    print("   Directives for caching mechanisms")
    print(f"   This response: {response.headers.get('Cache-Control', 'Not set')}")
    print()


def demonstrate_request_response_cycle():
    """Show the complete request-response cycle"""
    print("=" * 60)
    print("4. Request-Response Cycle")
    print("=" * 60)

    base_url = "https://jsonplaceholder.typicode.com"

    print("\nThe HTTP Request-Response Cycle:\n")
    print("1. Client prepares request")
    print("2. Client sends request to server")
    print("3. Server processes request")
    print("4. Server sends response back")
    print("5. Client processes response")
    print()

    print("--- Making a Request ---\n")

    # Prepare request
    url = f"{base_url}/posts"
    headers = {"Content-Type": "application/json"}
    data = {
        "title": "Understanding HTTP",
        "body": "Learning about request-response cycle",
        "userId": 1
    }

    print(f"URL: {url}")
    print(f"Method: POST")
    print(f"Headers: {json.dumps(headers, indent=2)}")
    print(f"Data: {json.dumps(data, indent=2)}")
    print("\nSending request...")

    # Send request and get response
    response = requests.post(url, json=data, headers=headers)

    print("\n--- Response Received ---\n")
    print(f"Status Code: {response.status_code}")
    print(f"Status Text: {response.reason}")
    print(f"Response Time: {response.elapsed.total_seconds()} seconds")
    print(f"Response Size: {len(response.content)} bytes")
    print(f"\nResponse Headers:")
    print(f"  Content-Type: {response.headers.get('Content-Type')}")
    print(f"  Content-Length: {response.headers.get('Content-Length')}")
    print(f"\nResponse Body:")
    print(json.dumps(response.json(), indent=2))
    print()


def demonstrate_query_parameters():
    """Show how to use query parameters"""
    print("=" * 60)
    print("5. Query Parameters")
    print("=" * 60)

    base_url = "https://jsonplaceholder.typicode.com"

    print("\nQuery parameters are used to filter or modify requests")
    print("Format: ?key1=value1&key2=value2")
    print()

    # Using query parameters
    print("--- Example: Filtering Posts ---\n")

    # Method 1: Parameters in URL
    response = requests.get(f"{base_url}/posts?userId=1")
    print(f"URL: {base_url}/posts?userId=1")
    print(f"Returns posts from user 1")
    print(f"Found {len(response.json())} posts")
    print()

    # Method 2: Parameters as dictionary (recommended)
    params = {
        "userId": 1,
        "_limit": 3  # Limit results to 3
    }
    response = requests.get(f"{base_url}/posts", params=params)
    print(f"Using params dictionary: {params}")
    print(f"Actual URL: {response.url}")
    print(f"\nReturned {len(response.json())} posts:")
    for post in response.json():
        print(f"  - Post {post['id']}: {post['title']}")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("HTTP Basics Demonstration")
    print("=" * 60 + "\n")

    demonstrate_http_methods()
    demonstrate_status_codes()
    demonstrate_headers()
    demonstrate_request_response_cycle()
    demonstrate_query_parameters()

    print("=" * 60)
    print("HTTP Basics Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
