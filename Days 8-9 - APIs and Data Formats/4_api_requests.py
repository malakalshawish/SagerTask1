"""
Making API Requests with Python
================================
This script demonstrates how to make various API requests using the requests library.
Covers: GET, POST, PUT, DELETE with real-world examples.

Best Practices:
- Always check response status codes
- Handle errors gracefully
- Use timeouts
- Validate data before sending
"""

import requests
import json
from typing import Dict, List, Optional

# Base URL for JSONPlaceholder API (free fake API for testing)
BASE_URL = "https://jsonplaceholder.typicode.com"

#how is this different from the previous file?
#This file focuses on making actual API requests to a live server using the requests library, while the previous file (3_http_basics.py) 
#was more about explaining HTTP concepts and demonstrating basic requests without as much error handling or real-world 
#examples. This file goes deeper into practical usage, error handling, and response properties, making it more comprehensive for 
#learning how to work with APIs in Python.

def make_get_request():
    """
    GET Request - Retrieve data from the server
    Used for: Reading/fetching data without modifying it
    """
    print("=" * 60)
    print("1. GET Requests - Retrieving Data")
    print("=" * 60)

    # Example 1: Get all posts
    print("\n--- Example 1: Get All Posts ---")
    try:
        response = requests.get(f"{BASE_URL}/posts", timeout=10)

        # Check if request was successful
        if response.status_code == 200:
            posts = response.json()
            print(f"Success! Retrieved {len(posts)} posts")
            print(f"First post: {json.dumps(posts[0], indent=2)}")
        else:
            print(f"Error: Status code {response.status_code}")

    except requests.exceptions.Timeout:
        print("Error: Request timed out")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    # Example 2: Get single post by ID
    print("\n--- Example 2: Get Single Post by ID ---")
    post_id = 5
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)

    if response.status_code == 200:
        post = response.json()
        print(f"Post {post_id}:")
        print(f"  Title: {post['title']}") #post is a dictionary representing the JSON response for the specific post, and we access the 'title' key to get the title of the post.
        print(f"  Body: {post['body'][:50]}...")
        print(f"  User ID: {post['userId']}")

    # Example 3: Get with query parameters (filtering)
    print("\n--- Example 3: Get with Query Parameters ---")
    params = {
        "userId": 1,
        "_limit": 5
    }
    response = requests.get(f"{BASE_URL}/posts", params=params, timeout=10)

    if response.status_code == 200:
        posts = response.json()
        print(f"Posts by User 1 (limited to 5):")
        for post in posts:
            print(f"  - {post['title']}")
    print()


def make_post_request():
    """
    POST Request - Create new data on the server
    Used for: Creating new resources, submitting forms
    """
    print("=" * 60)
    print("2. POST Requests - Creating Data")
    print("=" * 60)

    # Example 1: Create a new post
    print("\n--- Example 1: Create New Post ---")

    new_post = {
        "title": "Learning Python APIs",
        "body": "This is a post about learning to work with APIs in Python using the requests library.",
        "userId": 1
    }

    print(f"Creating post with data:")
    print(json.dumps(new_post, indent=2)) #json.dumps() is a function that converts a Python object into a JSON-formatted string.

    try:
        response = requests.post(
            f"{BASE_URL}/posts",
            json=new_post,  # Automatically sets Content-Type to application/json
            timeout=10
        )

        if response.status_code == 201:  # 201 = Created
            created_post = response.json()
            print(f"\nSuccess! Post created with ID: {created_post['id']}")
            print(f"Response: {json.dumps(created_post, indent=2)}")
        else:
            print(f"Unexpected status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error creating post: {e}")

    # Example 2: Create comment on a post
    print("\n--- Example 2: Create Comment ---")

    new_comment = {
        "postId": 1,
        "name": "Great Article!",
        "email": "user@example.com",
        "body": "Thanks for sharing this information. Very helpful!"
    }

    response = requests.post(
        f"{BASE_URL}/comments",
        json=new_comment,
        timeout=10
    )

    if response.status_code == 201:
        comment = response.json()
        print(f"Comment created with ID: {comment['id']}")
        print(f"Comment: {comment['body']}")
    print()


def make_put_request():
    """
    PUT Request - Update/Replace entire resource
    Used for: Completely replacing existing data
    """
    print("=" * 60)
    print("3. PUT Requests - Updating Data (Full Replace)")
    print("=" * 60)

    print("\n--- Example: Update Entire Post ---")

    post_id = 1

    # First, get the original post
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)
    original_post = response.json()
    print(f"Original Post:")
    print(json.dumps(original_post, indent=2))

    # Update the entire post
    updated_post = {
        "id": post_id,
        "title": "Updated: Complete Guide to Python",
        "body": "This post has been completely updated with new content.",
        "userId": 1
    }

    print(f"\nUpdating with:")
    print(json.dumps(updated_post, indent=2))

    try:
        response = requests.put(
            f"{BASE_URL}/posts/{post_id}",
            json=updated_post,
            timeout=10
        )

        if response.status_code == 200:
            result = response.json()
            print(f"\nSuccess! Post updated:")
            print(json.dumps(result, indent=2))
        else:
            print(f"Error: Status code {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error updating post: {e}")
    print()


def make_patch_request():
    """
    PATCH Request - Partially update resource
    Used for: Updating specific fields without affecting others
    """
    print("=" * 60)
    print("4. PATCH Requests - Partial Updates")
    print("=" * 60)

    print("\n--- Example: Update Only Title ---")

    post_id = 1

    # Only update the title, leave other fields unchanged
    partial_update = {
        "title": "Updated Title Only"
    }

    print(f"Updating only the title:")
    print(json.dumps(partial_update, indent=2))

    try:
        response = requests.patch(
            f"{BASE_URL}/posts/{post_id}",
            json=partial_update,
            timeout=10
        )

        if response.status_code == 200:
            result = response.json()
            print(f"\nSuccess! Post partially updated:")
            print(json.dumps(result, indent=2))
            print("\nNote: Other fields (body, userId) remain unchanged")
        else:
            print(f"Error: Status code {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    print()


def make_delete_request():
    """
    DELETE Request - Remove resource
    Used for: Deleting data from the server
    """
    print("=" * 60)
    print("5. DELETE Requests - Deleting Data")
    print("=" * 60)

    print("\n--- Example: Delete a Post ---")

    post_id = 1

    print(f"Deleting post with ID: {post_id}")

    try:
        response = requests.delete(
            f"{BASE_URL}/posts/{post_id}",
            timeout=10
        )

        if response.status_code == 200:
            print(f"Success! Post {post_id} deleted")
            print(f"Response: {response.text if response.text else 'Empty (Success)'}")
        else:
            print(f"Error: Status code {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Error deleting post: {e}")
    print()


def demonstrate_error_handling():
    """
    Demonstrate proper error handling for API requests
    """
    print("=" * 60)
    print("6. Error Handling Best Practices")
    print("=" * 60)

    print("\n--- Example 1: Handling 404 Not Found ---")

    try:
        # Try to get a non-existent post
        response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)

        if response.status_code == 404:
            print("Resource not found (404)")
            print("This is expected - the post doesn't exist")
        elif response.status_code == 200:
            print("Resource found!")
        else:
            print(f"Unexpected status: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")

    print("\n--- Example 2: Handling Network Errors ---")

    try:
        # Try to connect to invalid URL
        response = requests.get("https://invalid-url-that-doesnt-exist.com", timeout=5)
    except requests.exceptions.ConnectionError:
        print("Connection Error: Could not connect to server")
    except requests.exceptions.Timeout:
        print("Timeout Error: Request took too long")
    except requests.exceptions.RequestException as e:
        print(f"General Request Error: {e}")

    print("\n--- Example 3: Comprehensive Error Handling ---")

    def safe_api_request(url: str, method: str = "GET", **kwargs) -> Optional[Dict]:
        """
        Make API request with comprehensive error handling

        Args:
            url: API endpoint URL
            method: HTTP method (GET, POST, etc.)
            **kwargs: Additional arguments for requests

        Returns:
            Response JSON if successful, None if error
        """
        try:
            # Set default timeout if not provided
            if 'timeout' not in kwargs:
                kwargs['timeout'] = 10

            # Make request
            response = requests.request(method, url, **kwargs)

            # Check status code
            if response.status_code >= 200 and response.status_code < 300:
                return response.json() if response.text else None
            elif response.status_code == 404:
                print(f"Error: Resource not found (404)")
                return None
            elif response.status_code >= 500:
                print(f"Error: Server error ({response.status_code})")
                return None
            else:
                print(f"Error: Unexpected status code {response.status_code}")
                return None

        except requests.exceptions.Timeout:
            print("Error: Request timed out")
            return None
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to server")
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            return None
        except json.JSONDecodeError:
            print("Error: Could not parse JSON response")
            return None

    # Test the safe request function
    print("Testing safe_api_request function:")
    result = safe_api_request(f"{BASE_URL}/posts/1")
    if result:
        print(f"Success! Got post: {result['title']}")
    print()


def demonstrate_response_properties():
    """
    Show different properties and methods of Response object
    """
    print("=" * 60)
    print("7. Response Object Properties")
    print("=" * 60)

    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    print("\n--- Available Response Properties ---\n")

    print(f"1. status_code: {response.status_code}")
    print(f"   HTTP status code (200, 404, 500, etc.)")
    print()

    print(f"2. reason: {response.reason}")
    print(f"   HTTP status text (OK, Not Found, etc.)")
    print()

    print(f"3. url: {response.url}")
    print(f"   Final URL (after redirects)")
    print()

    print(f"4. headers: ")
    print(f"   Content-Type: {response.headers.get('Content-Type')}")
    print(f"   Content-Length: {response.headers.get('Content-Length')}")
    print()

    print(f"5. text: {response.text[:100]}...")
    print(f"   Response body as string")
    print()

    print(f"6. json(): {json.dumps(response.json(), indent=2)[:100]}...")
    print(f"   Parse JSON response")
    print()

    print(f"7. content: {str(response.content)[:100]}...")
    print(f"   Response body as bytes")
    print()

    print(f"8. elapsed: {response.elapsed}")
    print(f"   Time taken for request")
    print()

    print(f"9. ok: {response.ok}")
    print(f"   True if status code < 400")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("API Requests Demonstration")
    print("=" * 60 + "\n")

    make_get_request()
    make_post_request()
    make_put_request()
    make_patch_request()
    make_delete_request()
    demonstrate_error_handling()
    demonstrate_response_properties()

    print("=" * 60)
    print("API Requests Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
