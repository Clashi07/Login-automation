# Login Automation - Selenium + Pytest + Allure

Automated test suite for login flow testing using Selenium WebDriver, Pytest framework, and Allure reporting.

**Website**: https://pre-live.decoraan.com/

---

## 📁 Project Structure

```
LOGINFLOW_TEST/
├── config/
│   ├── __init__.py
│   └── config.py
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   └── login_page.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_login.py
├── utils/
│   └── __init__.py
├── venv/
├── allure-results/
├── .env
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## ⚙️ Prerequisites

- Python 3.8+
- Java 8+ (for Allure reports)
- Git

---

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/Clashi07/Login-automation.git
cd LOGINFLOW_TEST
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

**If PyPI is blocked/slow, use China mirror:**
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**Normal installation:**
```bash
pip install -r requirements.txt
```

### 5. Create `.env` File

Create `.env` in project root:

```env
# Test Credentials
TEST_EMAIL=testid2@gmail.com
TEST_OTP=123456

# Browser Configuration
BROWSER=chrome
HEADLESS=false

# Timeout Settings (seconds)
IMPLICIT_WAIT=10
EXPLICIT_WAIT=15
PAGE_LOAD_TIMEOUT=60

# Screenshots
SCREENSHOT_ON_SUCCESS=false
```

### 6. Run Tests

**Run all tests:**
```bash
pytest tests\test_login.py -v
```

**Run specific iteration:**
```bash
# Iteration 1
pytest tests/test_login.py::TestLogin::test_login_iteration_1 -v

# Iteration 2
pytest tests/test_login.py::TestLogin::test_login_iteration_2 -v

# Iteration 3
pytest tests/test_login.py::TestLogin::test_login_iteration_3 -v
```

### 7. Generate Allure Report

**Generate results:**
```bash
pytest tests\test_login.py -v --alluredir=allure-results
```

**Open report:**
```bash
allure serve allure-results
```

---

## 📊 Test Cases

| Test ID | Description | Type |
|---------|-------------|------|
| TC_LOGIN_001 | Login iteration 1 | Smoke |
| TC_LOGIN_002 | Login iteration 2 | Regression |
| TC_LOGIN_003 | Login iteration 3 | Smoke |

---

## 🛠️ Configuration

Edit `config/config.py` or `.env` file to modify:

- Test credentials
- Browser type (chrome/firefox/edge)
- Headless mode
- Timeout values
- Screenshot settings

---

## 🔧 Troubleshooting

### Issue: PyPI Connection Timeout
**Solution:** Use China mirror
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Issue: Element Not Found
**Solution:** Update locators in `pages/login_page.py`

### Issue: Allure Command Not Found
**Solution:** Install Allure
```bash
# Windows (Scoop)
scoop install allure

# Mac
brew install allure

# Or use npm
npm install -g allure-commandline
```

---

## 📦 Dependencies

```
selenium>=4.0.0
webdriver-manager>=3.8.0
pytest>=7.0.0
allure-pytest>=2.13.0
python-dotenv>=1.0.0
```

---

## 🎯 Features

✅ Page Object Model design pattern  
✅ Allure reporting with screenshots  
✅ Multiple test iterations  
✅ Configurable via .env file  
✅ Cross-browser support  
✅ Headless mode support  

---

## 📝 Project Files

- **`config/config.py`** - Test configuration
- **`pages/base_page.py`** - Base page with common methods
- **`pages/login_page.py`** - Login page object model
- **`tests/conftest.py`** - Pytest fixtures
- **`tests/test_login.py`** - Test cases
- **`pytest.ini`** - Pytest configuration
- **`.env`** - Environment variables

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

This project is for demonstration purposes.

---

## 👤 Author

**QA Intern Assignment**

---


For issues or questions, please open an issue in the repository.

---

**Note:** Ensure `.env` file is created before running tests. Update locators in `pages/login_page.py` if website structure changes.