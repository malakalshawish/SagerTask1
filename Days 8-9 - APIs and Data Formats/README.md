# Days 8-9: Working with APIs & Data Formats

A comprehensive Python learning project covering API interactions, data formats, and best practices for internship preparation.

## 📚 Topics Covered

### 1. **JSON and XML Parsing**
- JSON parsing with `json` module
- XML parsing with `xml.etree.ElementTree`
- Reading/writing structured data
- Handling nested data structures

### 2. **HTTP Basics**
- HTTP methods (GET, POST, PUT, DELETE, PATCH)
- Status codes (2xx, 3xx, 4xx, 5xx)
- Headers (Content-Type, Authorization, etc.)
- Request/Response cycle

### 3. **API Requests**
- Using the `requests` library
- Making different types of requests
- Query parameters
- Request/response handling

### 4. **Authentication**
- API Key authentication
- Bearer Token (JWT)
- Basic Authentication
- OAuth 2.0 flow
- Security best practices

### 5. **Pagination**
- Offset/Limit pagination
- Page-based pagination
- Cursor-based pagination
- Link header pagination

### 6. **Error Handling**
- Network errors
- HTTP errors
- Retry logic with exponential backoff
- Rate limiting
- Comprehensive error handling patterns

### 7. **Environment Variables**
- Using `os.environ`
- `.env` files with `python-dotenv`
- Secure secrets management
- Type conversion and validation

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to this directory**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables (optional):**
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your actual values (if needed)
nano .env  # or use any text editor
```

---

## 📁 Project Structure

```
Days 8-9 - APIs and Data Formats/
│
├── 1_json_parsing.py              # JSON fundamentals
├── 2_xml_parsing.py               # XML fundamentals
├── 3_http_basics.py               # HTTP concepts
├── 4_api_requests.py              # Making API calls
├── 5_authentication.py            # API authentication methods
├── 6_pagination_and_errors.py     # Pagination and error handling
├── 7_environment_variables.py     # Managing secrets
├── 8_comprehensive_example.py     # Complete real-world example
│
├── sample_data/                   # Sample data files
│   ├── books.json                 # Sample JSON data
│   ├── catalog.xml                # Sample XML data
│   ├── output.json                # Generated outputs
│   └── api_results.json           # API results
│
├── .env.example                   # Example environment file
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## 🎯 How to Use This Project

### Run Individual Scripts

Each script is self-contained and demonstrates specific concepts:

```bash
# Run JSON parsing examples
python 1_json_parsing.py

# Run XML parsing examples
python 2_xml_parsing.py

# Run HTTP basics
python 3_http_basics.py

# Run API requests examples
python 4_api_requests.py

# Run authentication examples
python 5_authentication.py

# Run pagination and error handling
python 6_pagination_and_errors.py

# Run environment variables examples
python 7_environment_variables.py

# Run comprehensive example (combines everything)
python 8_comprehensive_example.py
```

### Recommended Learning Path

1. **Start with fundamentals:**
   - `1_json_parsing.py` - Learn JSON basics
   - `2_xml_parsing.py` - Learn XML basics

2. **Understand HTTP:**
   - `3_http_basics.py` - HTTP methods, status codes, headers

3. **Make API calls:**
   - `4_api_requests.py` - GET, POST, PUT, DELETE requests

4. **Add authentication:**
   - `5_authentication.py` - Secure your API calls

5. **Handle real-world scenarios:**
   - `6_pagination_and_errors.py` - Pagination and error handling
   - `7_environment_variables.py` - Manage secrets properly

6. **See it all together:**
   - `8_comprehensive_example.py` - Complete example

---

## 💡 Key Concepts Explained

### JSON Parsing

```python
import json

# Parse JSON string
data = json.loads('{"name": "John", "age": 30}')

# Convert to JSON string
json_string = json.dumps(data, indent=2)

# Read from file
with open('data.json', 'r') as f:
    data = json.load(f)

# Write to file
with open('output.json', 'w') as f:
    json.dump(data, f, indent=2)
```

### XML Parsing

```python
import xml.etree.ElementTree as ET

# Parse XML file
tree = ET.parse('data.xml')
root = tree.getroot()

# Find elements
for item in root.findall('.//product'):
    name = item.find('name').text
    price = item.find('price').text
```

### Making API Requests

```python
import requests

# GET request
response = requests.get('https://api.example.com/data')
data = response.json()

# POST request
response = requests.post(
    'https://api.example.com/data',
    json={'key': 'value'}
)

# With authentication
headers = {'Authorization': 'Bearer YOUR_TOKEN'}
response = requests.get(url, headers=headers)
```

### Error Handling

```python
try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
    elif response.status_code == 404:
        print("Resource not found")
    else:
        print(f"Error: {response.status_code}")

except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
```

### Environment Variables

```python
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Access variables
api_key = os.getenv('API_KEY')
db_host = os.getenv('DB_HOST', 'localhost')
```

---

## 🔐 Security Best Practices

### DO ✅

- Use environment variables for sensitive data
- Add `.env` to `.gitignore`
- Use HTTPS for API calls
- Implement proper error handling
- Validate all inputs
- Use timeouts on requests
- Rotate API keys regularly
- Use minimal required permissions

### DON'T ❌

- Hardcode credentials in code
- Commit `.env` files to git
- Share API keys publicly
- Log sensitive data
- Use HTTP for sensitive requests
- Store passwords in plain text
- Ignore error handling
- Make unlimited retries

---

## 📖 API Testing Resources

### Free Public APIs for Testing

1. **JSONPlaceholder** (Used in examples)
   - URL: https://jsonplaceholder.typicode.com
   - No authentication required
   - REST API with posts, comments, users, etc.

2. **GitHub API**
   - URL: https://api.github.com
   - Optional authentication for higher rate limits
   - Great for learning real-world API patterns

3. **OpenWeatherMap**
   - URL: https://openweathermap.org/api
   - Free tier with API key
   - Real weather data

4. **Cat Facts API**
   - URL: https://catfact.ninja
   - No authentication
   - Simple, fun API for testing

5. **REST Countries**
   - URL: https://restcountries.com
   - No authentication
   - Country information

---

## 🛠 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Solution:** Install requirements
```bash
pip install -r requirements.txt
```

### Issue: "Connection timeout"
**Solution:** Check internet connection, increase timeout
```python
response = requests.get(url, timeout=30)
```

### Issue: "JSONDecodeError"
**Solution:** Check if response is actually JSON
```python
if response.headers.get('Content-Type') == 'application/json':
    data = response.json()
```

### Issue: "Rate limited (429)"
**Solution:** Implement delays between requests
```python
import time
time.sleep(1)  # Wait 1 second between requests
```

---

## 📝 Practice Exercises

1. **JSON Exercise:**
   - Read `books.json`
   - Filter books by genre
   - Calculate average publication year
   - Save results to new JSON file

2. **XML Exercise:**
   - Parse `catalog.xml`
   - Find products under $500
   - Calculate total inventory value
   - Create new XML with filtered results

3. **API Exercise:**
   - Use JSONPlaceholder API
   - Fetch all posts by user ID 1
   - Create a new post
   - Count comments per post

4. **Pagination Exercise:**
   - Fetch all 100 posts from JSONPlaceholder
   - Use pagination (10 items per page)
   - Calculate statistics on all posts

5. **Complete Project:**
   - Build a simple blog reader
   - Fetch posts from API
   - Save to local JSON file
   - Display in formatted output
   - Handle all errors gracefully

---

## 📚 Additional Resources

### Documentation
- [Requests Library](https://requests.readthedocs.io/)
- [JSON in Python](https://docs.python.org/3/library/json.html)
- [XML ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

### Learning
- [HTTP Status Codes](https://httpstatuses.com/)
- [REST API Tutorial](https://restfulapi.net/)
- [API Design Best Practices](https://swagger.io/resources/articles/best-practices-in-api-design/)

### Tools
- [Postman](https://www.postman.com/) - API testing tool
- [httpie](https://httpie.io/) - Command-line HTTP client
- [curl](https://curl.se/) - Command-line tool for transferring data

---

## 🎓 Internship Preparation Tips

### For Interviews:
- Understand REST principles
- Know HTTP methods and when to use each
- Explain status codes (200, 404, 500, etc.)
- Demonstrate error handling knowledge
- Show authentication understanding
- Explain pagination strategies

### For Practical Tasks:
- Always handle errors gracefully
- Write clean, well-documented code
- Use environment variables
- Implement retry logic
- Add logging
- Write tests
- Follow PEP 8 style guide

### Common Interview Questions:
1. What's the difference between GET and POST?
2. How do you handle API rate limiting?
3. What status code indicates success?
4. How do you secure API credentials?
5. What's pagination and why is it important?
6. How do you handle request timeouts?
7. What's the difference between PUT and PATCH?

---

## 🤝 Contributing

This is a learning project. Feel free to:
- Add more examples
- Improve documentation
- Fix bugs
- Suggest new topics

---

## 📄 License

This project is for educational purposes.

---

## 👤 Author

Created for Python learning and internship preparation.

---

## 📞 Support

For questions or issues:
1. Review the code comments
2. Check the official documentation links
3. Try the example APIs
4. Practice with the exercises

---

## ✨ Next Steps

After completing this project:

1. **Practice More:**
   - Build your own API client
   - Integrate real APIs into projects
   - Create a data dashboard

2. **Advanced Topics:**
   - Async API requests (aiohttp)
   - GraphQL APIs
   - WebSockets
   - API testing with pytest
   - Building your own REST API (Flask/FastAPI)

3. **Real Projects:**
   - Weather dashboard
   - News aggregator
   - Social media analyzer
   - E-commerce product tracker

---

