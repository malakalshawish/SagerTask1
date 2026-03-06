"""
Pagination and Error Handling in API Requests
==============================================
Topics covered:
1. Pagination strategies (offset, page-based, cursor-based)
2. Handling large datasets
3. Comprehensive error handling
4. Retry logic
5. Rate limiting

Real-world APIs often return large datasets split across multiple pages.
"""

import requests
import time
from typing import List, Dict, Optional
import json


#offset pagination is a common method for paginating API results, where you specify an offset (the number of items to skip) and a limit (the number of items to return).
#For example, if you want to retrieve items 21-30, you would set offset=20 and limit=10. This method is simple but can be inefficient for large datasets, as the server has
#to skip over the offset items before returning the results.
def demonstrate_offset_pagination():
    """
    Offset/Limit Pagination
    Format: ?offset=0&limit=10, ?offset=10&limit=10, etc.
    """
    print("=" * 60)
    print("1. Offset/Limit Pagination")
    print("=" * 60)

    print("\nHow it works:")
    print("- offset: Number of items to skip")
    print("- limit: Number of items to return")
    print("- Example: offset=20&limit=10 returns items 21-30")
    print()

    base_url = "https://jsonplaceholder.typicode.com/posts"

    print("--- Example: Fetching posts in batches ---\n")

    limit = 10
    all_posts = []

    # Fetch first 3 pages
    for page in range(3):
        offset = page * limit

        params = {
            '_start': offset,  # JSONPlaceholder uses _start
            '_limit': limit
        }

        print(f"Fetching page {page + 1} (offset={offset}, limit={limit})...")

        try:
            response = requests.get(base_url, params=params, timeout=10)

            if response.status_code == 200:
                posts = response.json()
                all_posts.extend(posts)
                print(f"  Retrieved {len(posts)} posts")
                print(f"  First post on this page: '{posts[0]['title'] if posts else 'None'}'")
            else:
                print(f"  Error: Status code {response.status_code}")
                break

        except requests.exceptions.RequestException as e:
            print(f"  Error: {e}")
            break

    print(f"\nTotal posts fetched: {len(all_posts)}")
    print()


#page-based pagination is a method of paginating API results where you specify a page number and the number of items per page.
#For example, if you want to retrieve the second page of results with 20 items per page, you would set page=2 and per_page=20. 
#This method is more intuitive for users but can still be inefficient for large datasets, as the server may need to calculate the offset internally.
def demonstrate_page_based_pagination():
    """
    Page-based Pagination
    Format: ?page=1&per_page=20, ?page=2&per_page=20, etc.
    """
    print("=" * 60)
    print("2. Page-Based Pagination")
    print("=" * 60)

    print("\nHow it works:")
    print("- page: Page number (usually starts at 1)")
    print("- per_page: Items per page")
    print("- Example: page=2&per_page=20 returns items 21-40")
    print()

    base_url = "https://jsonplaceholder.typicode.com/posts"

    print("--- Example: Fetching all posts page by page ---\n")

    per_page = 20
    current_page = 1
    all_posts = []

    while True:
        params = {
            '_page': current_page,
            '_limit': per_page
        }

        print(f"Fetching page {current_page}...")

        try:
            response = requests.get(base_url, params=params, timeout=10)

            if response.status_code == 200:
                posts = response.json()

                # If no posts returned, we've reached the end
                if not posts:
                    print("  No more posts, reached end")
                    break

                all_posts.extend(posts)
                print(f"  Retrieved {len(posts)} posts")

                current_page += 1

                # Stop after 3 pages for demo
                if current_page > 3:
                    print("  (Stopping at 3 pages for demo)")
                    break
            else:
                print(f"  Error: Status code {response.status_code}")
                break

        except requests.exceptions.RequestException as e:
            print(f"  Error: {e}")
            break

    print(f"\nTotal posts fetched: {len(all_posts)}")
    print()


#cursor-based pagination is a more efficient method for paginating large datasets, where the server returns a cursor 
#(a pointer to the current position in the dataset) along with the response.
#The client uses this cursor in the next request to fetch the next set of results. This method is more 
#efficient because it doesn't require the server to calculate offsets and can handle real-time changes in the dataset.
def demonstrate_cursor_pagination():
    """
    Cursor-based Pagination
    Format: ?cursor=abc123&limit=10
    Most efficient for large datasets
    """
    print("=" * 60)
    print("3. Cursor-Based Pagination")
    print("=" * 60)

    print("\nHow it works:")
    print("- cursor: Pointer to position in dataset")
    print("- Server returns next_cursor with response")
    print("- Use next_cursor for next request")
    print("- Benefits: Efficient, handles real-time changes")
    print()

    print("--- Conceptual Example ---\n")

    # Simulated cursor pagination (real API would provide cursors)
    def fetch_with_cursor(cursor: Optional[str] = None, limit: int = 10) -> Dict:
        """
        Simulated cursor-based pagination
        Real API would return: {data: [...], next_cursor: "xyz"}
        """
        base_url = "https://jsonplaceholder.typicode.com/posts"

        # In real scenario, cursor would be sent to API
        #what is a cursor? A cursor is a pointer or reference to a specific position in a dataset, 
        #often used in pagination to keep track of where the last retrieval left off.
        # For demo, we'll simulate the concept
        params = {'_limit': limit}

        response = requests.get(base_url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            # Simulate cursor (in reality, API provides this)
            has_more = len(data) == limit
            next_cursor = "simulated_cursor_xyz" if has_more else None

            return {
                'data': data,
                'next_cursor': next_cursor,
                'has_more': has_more
            }

        return {'data': [], 'next_cursor': None, 'has_more': False}

    # Fetch pages using cursor
    cursor = None
    page = 1

    while True:
        print(f"Fetching page {page}" + (f" (cursor: {cursor[:10]}...)" if cursor else ""))

        result = fetch_with_cursor(cursor=cursor, limit=5)

        print(f"  Retrieved {len(result['data'])} items")

        if not result['has_more']:
            print("  No more data")
            break

        cursor = result['next_cursor']
        page += 1

        # Stop after 2 pages for demo
        if page > 2:
            print("  (Stopping at 2 pages for demo)")
            break

    print()


#link header pagination is a method of paginating API results where the server includes a Link header in the response that contains URLs for the next, previous, first, and last pages of results.
#The client can parse this header to navigate through the pages of results. This method is commonly used in APIs like GitHub's REST API and provides a standardized way to handle pagination without relying on query parameters.
def demonstrate_link_header_pagination():
    """
    Link Header Pagination (GitHub style)
    Response includes Link header with pagination URLs
    """
    print("=" * 60)
    print("4. Link Header Pagination (GitHub Style)")
    print("=" * 60)

    print("\nHow it works:")
    print("- API returns Link header with pagination URLs")
    print("- Links: first, prev, next, last")
    print("- Example: Link: <url?page=2>; rel=\"next\"")
    print()

    print("--- Example: GitHub API ---\n")

    try:
        # GitHub API - get repositories
        response = requests.get(
            'https://api.github.com/users/github/repos',
            params={'per_page': 5},
            headers={'Accept': 'application/vnd.github.v3+json'},
            timeout=10
        )

        if response.status_code == 200:
            repos = response.json()
            print(f"Retrieved {len(repos)} repositories")

            # Check for Link header
            link_header = response.headers.get('Link', '')

            if link_header:
                print(f"\nLink Header: {link_header}")
                print("\nParsed links:")

                # Simple parsing (in production, use library like parse-link-header)
                for link in link_header.split(','):
                    if 'rel=' in link:
                        url_part = link.split(';')[0].strip('<> ')
                        rel_part = link.split('rel=')[1].strip('"')
                        print(f"  {rel_part}: {url_part}")
            else:
                print("No Link header (might be on first/last page)")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    print()


def demonstrate_error_handling():
    """
    Comprehensive error handling for API requests
    """
    print("=" * 60)
    print("5. Comprehensive Error Handling")
    print("=" * 60)

    print("\nTypes of errors to handle:")
    print("1. Network errors (ConnectionError, Timeout)")
    print("2. HTTP errors (4xx, 5xx status codes)")
    print("3. JSON parsing errors")
    print("4. Rate limiting")
    print("5. Unexpected responses")
    print()

    def fetch_with_error_handling(url: str, max_retries: int = 3) -> Optional[Dict]:
        """
        Fetch data with comprehensive error handling

        Args:
            url: API endpoint
            max_retries: Number of retry attempts

        Returns:
            Response data or None if all retries failed
        """
        retry_count = 0

        while retry_count < max_retries:
            try:
                response = requests.get(url, timeout=10)

                # Handle different status codes
                if response.status_code == 200:
                    return response.json()

                elif response.status_code == 429:  # Too Many Requests
                    # Check Retry-After header
                    retry_after = response.headers.get('Retry-After', 60)
                    print(f"Rate limited. Waiting {retry_after} seconds...")
                    time.sleep(int(retry_after))
                    retry_count += 1
                    continue

                elif response.status_code == 404:
                    print("Error: Resource not found (404)")
                    return None

                elif response.status_code >= 500:
                    print(f"Server error ({response.status_code}). Retrying...")
                    retry_count += 1
                    time.sleep(2 ** retry_count)  # Exponential backoff
                    continue

                else:
                    print(f"Unexpected status code: {response.status_code}")
                    return None

            except requests.exceptions.Timeout:
                print(f"Request timed out. Retry {retry_count + 1}/{max_retries}")
                retry_count += 1
                time.sleep(2 ** retry_count)

            except requests.exceptions.ConnectionError:
                print(f"Connection error. Retry {retry_count + 1}/{max_retries}")
                retry_count += 1
                time.sleep(2 ** retry_count)

            except json.JSONDecodeError:
                print("Error: Could not parse JSON response")
                return None

            except requests.exceptions.RequestException as e:
                print(f"Request error: {e}")
                return None

        print(f"Failed after {max_retries} retries")
        return None

    # Test error handling
    print("--- Testing Error Handling ---\n")

    # Test with valid URL
    print("Test 1: Valid request")
    result = fetch_with_error_handling('https://jsonplaceholder.typicode.com/posts/1')
    if result:
        print(f"Success! Got: {result['title']}\n")

    # Test with 404
    print("Test 2: Not Found (404)")
    result = fetch_with_error_handling('https://jsonplaceholder.typicode.com/posts/99999')
    print()

    # Test with invalid URL
    print("Test 3: Invalid URL (will timeout/fail)")
    result = fetch_with_error_handling('https://invalid-url-xyz-123.com', max_retries=2)
    print()


def demonstrate_rate_limiting():
    """
    Handle API rate limiting
    """
    print("=" * 60)
    print("6. Rate Limiting Handling")
    print("=" * 60)

    print("\nRate limiting concepts:")
    print("- APIs limit requests per time period")
    print("- Common limits: 100 requests/hour, 1000 requests/day")
    print("- Response includes rate limit headers")
    print("- Handle with retries and delays")
    print()

    print("--- Example: Checking Rate Limit Headers ---\n")

    try:
        response = requests.get(
            'https://api.github.com/users/github',
            headers={'Accept': 'application/vnd.github.v3+json'},
            timeout=10
        )

        if response.status_code == 200:
            print("Rate limit headers (GitHub):")
            print(f"  X-RateLimit-Limit: {response.headers.get('X-RateLimit-Limit')}")
            print(f"  X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining')}")
            print(f"  X-RateLimit-Reset: {response.headers.get('X-RateLimit-Reset')}")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

    print("\n--- Rate Limiting Strategy ---\n")

    def make_request_with_rate_limit(url: str, requests_per_second: float = 1.0):
        """
        Make request with rate limiting

        Args:
            url: API endpoint
            requests_per_second: Maximum requests per second
        """
        delay = 1.0 / requests_per_second

        response = requests.get(url, timeout=10)

        # Wait before next request
        time.sleep(delay)

        return response

    print(f"Strategy: Limit to 1 request per second")
    print(f"Delay between requests: 1.0 second")
    print("This prevents hitting rate limits")
    print()


def demonstrate_best_practices():
    """
    Best practices for pagination and error handling
    """
    print("=" * 60)
    print("7. Best Practices Summary")
    print("=" * 60)

    print("\n✅ Pagination Best Practices:")
    print("  1. Use cursor pagination for large datasets")
    print("  2. Implement reasonable page sizes (10-100 items)")
    print("  3. Cache results when appropriate")
    print("  4. Show progress for long operations")
    print("  5. Allow users to stop pagination")
    print("  6. Handle empty pages gracefully")
    print()

    print("✅ Error Handling Best Practices:")
    print("  1. Always set timeouts on requests")
    print("  2. Implement exponential backoff for retries")
    print("  3. Log errors with context")
    print("  4. Provide user-friendly error messages")
    print("  5. Handle rate limiting gracefully")
    print("  6. Validate responses before processing")
    print("  7. Don't retry indefinitely")
    print()

    print("✅ Production Tips:")
    print("  1. Monitor API usage and costs")
    print("  2. Implement circuit breakers")
    print("  3. Use connection pooling")
    print("  4. Cache aggressively")
    print("  5. Handle partial failures")
    print("  6. Set up alerts for failures")
    print()


def main():
    """Main function to run all demonstrations"""
    print("\n" + "=" * 60)
    print("Pagination and Error Handling Demonstration")
    print("=" * 60 + "\n")

    demonstrate_offset_pagination()
    demonstrate_page_based_pagination()
    demonstrate_cursor_pagination()
    demonstrate_link_header_pagination()
    demonstrate_error_handling()
    demonstrate_rate_limiting()
    demonstrate_best_practices()

    print("=" * 60)
    print("Pagination and Error Handling Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
