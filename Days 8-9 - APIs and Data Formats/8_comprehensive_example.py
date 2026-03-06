"""
Comprehensive API Example - Weather Dashboard
==============================================
This script combines all concepts learned:
- API requests (GET, POST)
- Error handling and retries
- Pagination
- Authentication
- Environment variables
- JSON parsing
- Best practices

A real-world example that fetches and processes weather data from multiple sources.
"""

import requests
import os
import json
import time
from typing import Dict, List, Optional
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()


class APIClient:
    """
    Base API client with error handling, retries, and rate limiting
    """

    def __init__(self, base_url: str, api_key: Optional[str] = None, timeout: int = 10):
        """
        Initialize API client

        Args:
            base_url: Base URL for the API
            api_key: Optional API key for authentication
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.timeout = timeout
        self.session = requests.Session()

        # Set default headers
        self.session.headers.update({
            'User-Agent': 'Python-API-Learning/1.0',
            'Accept': 'application/json'
        })

        # Add API key to headers if provided
        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}'
            })

    def _make_request(
        self,
        method: str,
        endpoint: str,
        max_retries: int = 3,
        **kwargs
    ) -> Optional[requests.Response]:
        """
        Make HTTP request with error handling and retries

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint (relative to base_url)
            max_retries: Maximum number of retry attempts
            **kwargs: Additional arguments for requests

        Returns:
            Response object or None if failed
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        retry_count = 0

        while retry_count < max_retries:
            try:
                response = self.session.request(
                    method,
                    url,
                    timeout=self.timeout,
                    **kwargs
                )

                # Handle different status codes
                if response.status_code == 200:
                    return response

                elif response.status_code == 201:  # Created
                    return response

                elif response.status_code == 404:
                    print(f"Error: Resource not found (404): {url}")
                    return None

                elif response.status_code == 429:  # Rate limit
                    retry_after = int(response.headers.get('Retry-After', 60))
                    print(f"Rate limited. Waiting {retry_after} seconds...")
                    time.sleep(retry_after)
                    retry_count += 1
                    continue

                elif response.status_code >= 500:  # Server error
                    print(f"Server error ({response.status_code}). Retry {retry_count + 1}/{max_retries}")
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

            except requests.exceptions.RequestException as e:
                print(f"Request error: {e}")
                return None

        print(f"Failed after {max_retries} retries")
        return None

    def get(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Optional[Dict]:
        """
        Make GET request

        Args:
            endpoint: API endpoint
            params: Query parameters
            **kwargs: Additional arguments

        Returns:
            Response JSON or None if failed
        """
        response = self._make_request('GET', endpoint, params=params, **kwargs)
        if response and response.status_code == 200:
            try:
                return response.json()
            except json.JSONDecodeError:
                print("Error: Could not parse JSON response")
                return None
        return None

    def post(self, endpoint: str, data: Optional[Dict] = None, **kwargs) -> Optional[Dict]:
        """
        Make POST request

        Args:
            endpoint: API endpoint
            data: Request body data
            **kwargs: Additional arguments

        Returns:
            Response JSON or None if failed
        """
        response = self._make_request('POST', endpoint, json=data, **kwargs)
        if response and response.status_code in (200, 201):
            try:
                return response.json()
            except json.JSONDecodeError:
                print("Error: Could not parse JSON response")
                return None
        return None

    def paginate(
        self,
        endpoint: str,
        params: Optional[Dict] = None,
        limit_param: str = '_limit',
        page_param: str = '_page',
        per_page: int = 20,
        max_pages: Optional[int] = None
    ) -> List[Dict]:
        """
        Fetch all pages of data

        Args:
            endpoint: API endpoint
            params: Base query parameters
            limit_param: Name of limit parameter
            page_param: Name of page parameter
            per_page: Items per page
            max_pages: Maximum pages to fetch (None = all)

        Returns:
            List of all items from all pages
        """
        if params is None:
            params = {}

        all_items = []
        current_page = 1

        while True:
            # Add pagination parameters
            page_params = params.copy()
            page_params[page_param] = current_page
            page_params[limit_param] = per_page

            print(f"Fetching page {current_page}...")

            # Fetch page
            items = self.get(endpoint, params=page_params)

            if not items:
                break

            all_items.extend(items)
            print(f"  Retrieved {len(items)} items (total: {len(all_items)})")

            # Check if we should continue
            if len(items) < per_page:
                print("Reached end of data")
                break

            if max_pages and current_page >= max_pages:
                print(f"Reached max pages limit ({max_pages})")
                break

            current_page += 1
            time.sleep(0.1)  # Rate limiting

        return all_items


class PostsAPI:
    """
    Example API client for JSONPlaceholder posts
    """

    def __init__(self):
        self.client = APIClient('https://jsonplaceholder.typicode.com')

    def get_all_posts(self, max_pages: int = 2) -> List[Dict]:
        """Get all posts with pagination"""
        print("\n" + "=" * 60)
        print("Fetching Posts with Pagination")
        print("=" * 60 + "\n")

        posts = self.client.paginate(
            'posts',
            per_page=20,
            max_pages=max_pages
        )

        return posts

    def get_post(self, post_id: int) -> Optional[Dict]:
        """Get single post by ID"""
        print(f"\nFetching post {post_id}...")
        return self.client.get(f'posts/{post_id}')

    def create_post(self, title: str, body: str, user_id: int) -> Optional[Dict]:
        """Create new post"""
        print(f"\nCreating new post: {title}")

        data = {
            'title': title,
            'body': body,
            'userId': user_id
        }

        return self.client.post('posts', data=data)

    def get_user_posts(self, user_id: int) -> List[Dict]:
        """Get all posts by specific user"""
        print(f"\nFetching posts by user {user_id}...")

        params = {'userId': user_id}
        posts = self.client.get('posts', params=params)

        return posts if posts else []

    def search_posts(self, keyword: str) -> List[Dict]:
        """Search posts by keyword in title"""
        print(f"\nSearching posts for keyword: '{keyword}'...")

        all_posts = self.client.get('posts')

        if not all_posts:
            return []

        # Filter posts containing keyword
        matching_posts = [
            post for post in all_posts
            if keyword.lower() in post['title'].lower()
        ]

        print(f"Found {len(matching_posts)} matching posts")
        return matching_posts


class DataProcessor:
    """
    Process and analyze API data
    """

    @staticmethod
    def analyze_posts(posts: List[Dict]) -> Dict:
        """
        Analyze posts data

        Args:
            posts: List of post dictionaries

        Returns:
            Analysis results
        """
        if not posts:
            return {}

        # Count posts by user
        user_counts = {}
        for post in posts:
            user_id = post['userId']
            user_counts[user_id] = user_counts.get(user_id, 0) + 1

        # Find longest and shortest posts
        longest_post = max(posts, key=lambda p: len(p['body']))
        shortest_post = min(posts, key=lambda p: len(p['body']))

        # Calculate average title length
        avg_title_length = sum(len(p['title']) for p in posts) / len(posts)

        return {
            'total_posts': len(posts),
            'unique_users': len(user_counts),
            'posts_by_user': user_counts,
            'most_active_user': max(user_counts.items(), key=lambda x: x[1])[0],
            'longest_post': {
                'id': longest_post['id'],
                'title': longest_post['title'],
                'length': len(longest_post['body'])
            },
            'shortest_post': {
                'id': shortest_post['id'],
                'title': shortest_post['title'],
                'length': len(shortest_post['body'])
            },
            'avg_title_length': round(avg_title_length, 2)
        }

    @staticmethod
    def save_to_json(data: Dict, filename: str) -> None:
        """
        Save data to JSON file

        Args:
            data: Data to save
            filename: Output filename
        """
        from pathlib import Path

        output_path = Path(__file__).parent / 'sample_data' / filename

        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

        print(f"\nData saved to: {output_path}")

    @staticmethod
    def print_analysis(analysis: Dict) -> None:
        """
        Print analysis results

        Args:
            analysis: Analysis dictionary
        """
        print("\n" + "=" * 60)
        print("Data Analysis Results")
        print("=" * 60 + "\n")

        print(f"Total Posts: {analysis['total_posts']}")
        print(f"Unique Users: {analysis['unique_users']}")
        print(f"Most Active User: User {analysis['most_active_user']} " +
              f"({analysis['posts_by_user'][analysis['most_active_user']]} posts)")
        print(f"Average Title Length: {analysis['avg_title_length']} characters")
        print()

        print("Longest Post:")
        print(f"  ID: {analysis['longest_post']['id']}")
        print(f"  Title: {analysis['longest_post']['title']}")
        print(f"  Length: {analysis['longest_post']['length']} characters")
        print()

        print("Shortest Post:")
        print(f"  ID: {analysis['shortest_post']['id']}")
        print(f"  Title: {analysis['shortest_post']['title']}")
        print(f"  Length: {analysis['shortest_post']['length']} characters")
        print()


def validate_environment():
    """
    Validate required environment variables
    """
    print("=" * 60)
    print("Environment Validation")
    print("=" * 60 + "\n")

    # Optional variables for this demo
    api_key = os.getenv('API_KEY')
    if api_key:
        print(f"✅ API_KEY: {'*' * 20} (set)")
    else:
        print("ℹ️  API_KEY: Not set (not required for demo)")

    print("\n✅ Environment validation complete")
    print()


def demonstrate_workflow():
    """
    Demonstrate complete API workflow
    """
    print("\n" + "=" * 70)
    print("COMPREHENSIVE API EXAMPLE - POSTS DASHBOARD")
    print("=" * 70 + "\n")

    # Validate environment
    validate_environment()

    # Initialize API client
    posts_api = PostsAPI()
    processor = DataProcessor()

    # Example 1: Get single post
    print("\n" + "=" * 60)
    print("Example 1: Get Single Post")
    print("=" * 60)

    post = posts_api.get_post(1)
    if post:
        print(f"\nPost ID: {post['id']}")
        print(f"Title: {post['title']}")
        print(f"Body: {post['body'][:100]}...")
        print(f"User ID: {post['userId']}")

    # Example 2: Create new post
    print("\n" + "=" * 60)
    print("Example 2: Create New Post")
    print("=" * 60)

    new_post = posts_api.create_post(
        title="Learning Python APIs",
        body="This is a comprehensive example of working with APIs in Python. " +
             "It demonstrates error handling, pagination, and best practices.",
        user_id=1
    )

    if new_post:
        print(f"\n✅ Post created successfully!")
        print(f"Post ID: {new_post['id']}")
        print(f"Title: {new_post['title']}")

    # Example 3: Get user posts
    print("\n" + "=" * 60)
    print("Example 3: Get Posts by User")
    print("=" * 60)

    user_posts = posts_api.get_user_posts(user_id=1)
    print(f"\nUser 1 has {len(user_posts)} posts:")
    for post in user_posts[:3]:  # Show first 3
        print(f"  - {post['title']}")

    # Example 4: Search posts
    print("\n" + "=" * 60)
    print("Example 4: Search Posts")
    print("=" * 60)

    search_results = posts_api.search_posts('qui')
    print(f"\nSearch results:")
    for post in search_results[:5]:  # Show first 5
        print(f"  - {post['title']}")

    # Example 5: Pagination
    print("\n" + "=" * 60)
    print("Example 5: Fetch with Pagination")
    print("=" * 60)

    all_posts = posts_api.get_all_posts(max_pages=2)
    print(f"\nTotal posts fetched: {len(all_posts)}")

    # Example 6: Analyze data
    print("\n" + "=" * 60)
    print("Example 6: Analyze Data")
    print("=" * 60)

    analysis = processor.analyze_posts(all_posts)
    processor.print_analysis(analysis)

    # Example 7: Save results
    print("\n" + "=" * 60)
    print("Example 7: Save Results")
    print("=" * 60)

    output_data = {
        'timestamp': datetime.now().isoformat(),
        'total_posts': len(all_posts),
        'analysis': analysis,
        'sample_posts': all_posts[:5]  # Save first 5 posts
    }

    processor.save_to_json(output_data, 'api_results.json')

    # Final summary
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE")
    print("=" * 70)
    print("\nWhat we covered:")
    print("✅ API requests (GET, POST)")
    print("✅ Error handling and retries")
    print("✅ Pagination")
    print("✅ Rate limiting")
    print("✅ Data processing")
    print("✅ JSON parsing and saving")
    print("✅ Environment variables")
    print("✅ Best practices")
    print("\n" + "=" * 70 + "\n")


def main():
    """Main function"""
    try:
        demonstrate_workflow()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
