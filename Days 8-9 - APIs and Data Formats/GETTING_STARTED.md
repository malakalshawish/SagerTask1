# Getting Started - Days 8-9

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
cd "Task1 - Python/Days 8-9 - APIs and Data Formats"
pip install -r requirements.txt
```

### Step 2: Verify Setup
```bash
python 0_quick_start.py
```

### Step 3: Start Learning!
```bash
python 1_json_parsing.py
```

---

## 📚 What You'll Learn

This project covers **everything you need** to work with APIs in Python:

### Core Topics
- ✅ **JSON & XML Parsing** - Read and write data formats
- ✅ **HTTP Basics** - Methods, status codes, headers
- ✅ **API Requests** - GET, POST, PUT, DELETE, PATCH
- ✅ **Authentication** - API keys, Bearer tokens, OAuth
- ✅ **Pagination** - Handle large datasets
- ✅ **Error Handling** - Retry logic, timeouts, rate limiting
- ✅ **Environment Variables** - Secure credential management

---

## 📖 Learning Path

### Beginner (Start Here!)
1. **[0_quick_start.py](0_quick_start.py)** ← Test your setup first
2. **[1_json_parsing.py](1_json_parsing.py)** - JSON basics
3. **[2_xml_parsing.py](2_xml_parsing.py)** - XML basics

### Intermediate
4. **[3_http_basics.py](3_http_basics.py)** - HTTP concepts
5. **[4_api_requests.py](4_api_requests.py)** - Making API calls
6. **[5_authentication.py](5_authentication.py)** - Secure your requests

### Advanced
7. **[6_pagination_and_errors.py](6_pagination_and_errors.py)** - Handle real scenarios
8. **[7_environment_variables.py](7_environment_variables.py)** - Manage secrets
9. **[8_comprehensive_example.py](8_comprehensive_example.py)** - See it all together

---

## 🎯 What Each Script Does

| Script | What It Teaches | Run Time |
|--------|----------------|----------|
| `0_quick_start.py` | Verifies your setup | 10 seconds |
| `1_json_parsing.py` | JSON reading, writing, nested data | 2 minutes |
| `2_xml_parsing.py` | XML parsing, creation, modification | 2 minutes |
| `3_http_basics.py` | HTTP methods, status codes, headers | 3 minutes |
| `4_api_requests.py` | GET, POST, PUT, DELETE requests | 3 minutes |
| `5_authentication.py` | API keys, tokens, OAuth | 2 minutes |
| `6_pagination_and_errors.py` | Pagination strategies, error handling | 4 minutes |
| `7_environment_variables.py` | Secure credential management | 2 minutes |
| `8_comprehensive_example.py` | Complete real-world example | 5 minutes |

**Total Learning Time:** About 25-30 minutes

---

## 💻 How to Run

### Run Individual Scripts
```bash
# Navigate to the directory
cd "Task1 - Python/Days 8-9 - APIs and Data Formats"

# Run any script
python 1_json_parsing.py
python 2_xml_parsing.py
python 3_http_basics.py
# ... etc
```

### Run All Scripts (Sequential Learning)
```bash
# Run them in order for complete learning
python 0_quick_start.py && \
python 1_json_parsing.py && \
python 2_xml_parsing.py && \
python 3_http_basics.py && \
python 4_api_requests.py && \
python 5_authentication.py && \
python 6_pagination_and_errors.py && \
python 7_environment_variables.py && \
python 8_comprehensive_example.py
```

---

## 🔑 Key Features

### Clean Code
- ✅ Well-commented and documented
- ✅ Follows Python best practices (PEP 8)
- ✅ Professional structure
- ✅ Ready for internship portfolios

### Comprehensive Examples
- ✅ Real API usage (JSONPlaceholder, GitHub)
- ✅ Error handling patterns
- ✅ Production-ready code
- ✅ Security best practices

### Learning-Friendly
- ✅ Step-by-step explanations
- ✅ Visual output
- ✅ Progressive difficulty
- ✅ Practical examples

---

## 📁 Project Structure

```
Days 8-9 - APIs and Data Formats/
│
├── 📘 GETTING_STARTED.md          ← You are here!
├── 📘 README.md                   ← Comprehensive guide
│
├── 🐍 0_quick_start.py            ← Start here - verify setup
├── 🐍 1_json_parsing.py           ← JSON fundamentals
├── 🐍 2_xml_parsing.py            ← XML fundamentals
├── 🐍 3_http_basics.py            ← HTTP concepts
├── 🐍 4_api_requests.py           ← API requests
├── 🐍 5_authentication.py         ← Authentication
├── 🐍 6_pagination_and_errors.py  ← Pagination & errors
├── 🐍 7_environment_variables.py  ← Environment management
├── 🐍 8_comprehensive_example.py  ← Complete example
│
├── 📂 sample_data/                ← Sample files
│   ├── books.json                 ← JSON examples
│   └── catalog.xml                ← XML examples
│
├── 📄 requirements.txt            ← Dependencies
├── 📄 .env.example                ← Environment template
└── 📄 .gitignore                  ← Git ignore file
```

---

## 🎓 For Your Internship

### What Interviewers Want to See

**Knowledge:**
- ✅ Understanding of REST APIs
- ✅ HTTP methods and status codes
- ✅ Error handling strategies
- ✅ Security best practices

**Skills:**
- ✅ Making API requests
- ✅ Parsing JSON/XML
- ✅ Handling pagination
- ✅ Managing credentials securely

**Code Quality:**
- ✅ Clean, readable code
- ✅ Proper error handling
- ✅ Good documentation
- ✅ Following best practices

### Common Interview Questions (You'll Be Prepared!)

1. **What's the difference between GET and POST?**
   → See `3_http_basics.py` and `4_api_requests.py`

2. **How do you handle API rate limiting?**
   → See `6_pagination_and_errors.py`

3. **How do you secure API credentials?**
   → See `5_authentication.py` and `7_environment_variables.py`

4. **What status code indicates success?**
   → See `3_http_basics.py`

5. **How do you handle pagination?**
   → See `6_pagination_and_errors.py`

---

## 🆘 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'requests'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Connection timeout"
**Solution:**
- Check your internet connection
- Some APIs might be temporarily down
- Try increasing timeout in code

### Issue: "Rate limited (429)"
**Solution:**
- Wait a moment between requests
- See `6_pagination_and_errors.py` for handling strategies

### Issue: Scripts run but output is too fast
**Solution:**
- Read the output carefully
- Run with `python script.py | less` to scroll
- Check the generated files in `sample_data/`

---

## 💡 Pro Tips

1. **Read the Code Comments**
   - Every script has detailed comments
   - Explains WHY, not just WHAT

2. **Modify the Examples**
   - Change parameters
   - Try different APIs
   - Break it and fix it!

3. **Use the README.md**
   - Has comprehensive explanations
   - Includes practice exercises
   - Lists additional resources

4. **Check Generated Files**
   - Look in `sample_data/` folder
   - See what the scripts create
   - Understand the output formats

5. **Practice, Practice, Practice**
   - Run scripts multiple times
   - Try the exercises in README.md
   - Build your own API client

---

## 🎯 Your 30-Minute Learning Plan

### Minutes 0-5: Setup
```bash
python 0_quick_start.py
```

### Minutes 5-10: Data Formats
```bash
python 1_json_parsing.py
python 2_xml_parsing.py
```

### Minutes 10-20: APIs
```bash
python 3_http_basics.py
python 4_api_requests.py
python 5_authentication.py
```

### Minutes 20-30: Advanced
```bash
python 6_pagination_and_errors.py
python 7_environment_variables.py
python 8_comprehensive_example.py
```

### After 30 Minutes: Practice!
- Read the README.md for exercises
- Modify the scripts
- Build something new!

---

## 🌟 What Makes This Special

✨ **Production-Ready Code** - Not just tutorials, but real patterns used in industry

✨ **Complete Coverage** - Everything from basics to advanced topics

✨ **Well-Documented** - Every line explained, every concept covered

✨ **Practical Examples** - Real APIs, real scenarios, real solutions

✨ **Interview-Ready** - Covers common interview questions and topics

✨ **Best Practices** - Security, error handling, clean code

---

## 🚀 Ready to Start?

```bash
# 1. Make sure you're in the right directory
cd "Task1 - Python/Days 8-9 - APIs and Data Formats"

# 2. Install dependencies (if not done yet)
pip install -r requirements.txt

# 3. Run the quick start
python 0_quick_start.py

# 4. Start learning!
python 1_json_parsing.py
```

---

## 📚 Additional Resources

- **[README.md](README.md)** - Comprehensive documentation
- **sample_data/** - Example data files
- **requirements.txt** - All dependencies listed

---

## 🎉 You've Got This!

Remember:
- 💪 Everyone starts as a beginner
- 📚 Learning takes time - be patient
- 🔨 Practice makes perfect
- 🤝 Don't hesitate to experiment

**Happy Learning! 🚀**

---

*Created for Python learning and internship preparation.*
*Last updated: March 2024*
