# SauceDemo E-Commerce Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.27-green)
![PyTest](https://img.shields.io/badge/PyTest-8.3-orange)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

## What This Project Does

I built this test automation framework to practice real-world SDET skills. It tests the SauceDemo shopping site (a demo e-commerce app) using Python, Selenium, and PyTest. The goal was to create something production-ready that shows I can design maintainable test frameworks, not just write test scripts.

**Testing:** [SauceDemo](https://www.saucedemo.com/)

---

## What I've Built So Far

- Page Object Model (POM) structure to keep tests clean and maintainable
- Dynamic locators that work across different products
- Smart waits so tests don't randomly fail
- JSON and CSV files for test data (makes updating tests way easier)
- Screenshots when things break
- HTML reports that actually look professional

**Still working on:** Database validation, parallel execution, and getting this running in Jenkins/Docker.

---

## Tech I'm Using

- **Python 3.11** - Main language
- **Selenium** - Browser automation
- **PyTest** - Test runner (way better than unittest)
- **WebDriverManager** - Auto-downloads ChromeDriver so I don't have to manage it manually
- **MySQL** - Planning to add database checks for orders
- **Jenkins/GitHub Actions** - For CI/CD (on my roadmap)

---

## How the Code is Organized
```
ecommerce_automation/
│
├── config/
│   └── config.py              # All settings in one place (URLs, timeouts, etc.)
│
├── pages/
│   ├── base_page.py           # Common methods every page uses
│   ├── login_page.py          # Login page stuff
│   ├── products_page.py       # Product listing and cart actions
│   └── cart_page.py           # Shopping cart (coming soon)
│
├── tests/
│   ├── conftest.py            # PyTest setup (opens/closes browser)
│   ├── test_login.py          # Login tests
│   └── test_purchase_flow.py  # Full checkout flow
│
├── testdata/
│   ├── users.json             # Test user credentials
│   └── products.csv           # Product info
│
└── utils/
    └── helpers.py             # Helper functions I use everywhere
```

I tried to keep it simple - each file has one job and the names make it obvious what they do.

---

## Getting Started

You'll need Python 3.11+ and Chrome installed. Here's how to get it running:

**1. Clone this repo**
```bash
git clone https://github.com/YOUR_USERNAME/saucedemo-test-automation.git
cd saucedemo-test-automation
```

**2. Set up a virtual environment** (keeps dependencies isolated)
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

That's it. WebDriverManager handles the ChromeDriver setup automatically.

---

## Running Tests

**Run everything:**
```bash
pytest tests/ -v
```

**Run just login tests:**
```bash
pytest tests/test_login.py -v
```

**Run only smoke tests:**
```bash
pytest -m smoke -v
```

**Generate an HTML report:**
```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

The `-v` flag just makes output more readable.

---

## What's Working

| Feature | Tests | Status |
|---------|-------|--------|
| Login | 5 tests | Done |
| Product browsing | 3 tests | Working on it |
| Shopping cart | - | Next up |
| Checkout | - | Planned |

I'm aiming for 85%+ coverage of the main user flows.

---

## Quick Example

Here's what a test looks like:
```python
def test_successful_login(login_page):
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert login_page.is_login_successful()
```

When you run it:
```
tests/test_login.py::test_successful_login 
🚀 Starting browser...
✅ Standard user login successful
PASSED
🛑 Closing browser...
```

Clean and easy to read.

---

## What's Next

**Right now (Phase 2):**
- Finish cart and checkout page objects
- Complete end-to-end purchase tests
- Add more data-driven tests

**Soon (Phase 3):**
- MySQL integration for order validation
- Parallel test execution
- Allure reports (they look way better than HTML)
- Cross-browser testing

**Eventually (Phase 4):**
- Jenkins pipeline
- Dockerize everything
- GitHub Actions for auto-running tests

---

## Things I've Learned

Some lessons from building this:

- Explicit waits > implicit waits (way more reliable)
- Page Object Model actually makes a huge difference for maintenance
- Dynamic locators are tricky but worth it
- Good test data management saves so much time
- Screenshots on failure are a lifesaver for debugging

---

## Known Quirks

SauceDemo has some intentional bugs for testing practice:
- `problem_user` - Images don't load (on purpose)
- `performance_glitch_user` - Everything loads slow (by design)

These are features, not bugs in my framework!

---

## Want to Contribute?

This is mainly a learning/portfolio project, but if you spot something that could be better, feel free to open an issue or PR. Always happy to learn.

---

## About Me

**Sindhu Sundararajan**  
SDET | Test Automation Engineer 

📧 sundararajansindhu96@gmail.com  
[https://www.linkedin.com/in/sindhusundararajan]  

---

## Thanks To

- SauceDemo team for the test site
- Selenium and PyTest communities for great documentation
- Everyone who answered my Stack Overflow questions

---

**If this helped you learn something, star the repo!** ⭐
