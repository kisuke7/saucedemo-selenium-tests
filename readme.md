# SauceDemo Selenium Automation Tests

## Project Overview
This project contains **automated functional tests** for the [Sauce Demo](https://www.saucedemo.com/) e-commerce web application.  
It demonstrates how Selenium can be used to automate browser interactions for testing login, product selection, cart functionality, and logout workflows.

**Website Features Tested:**
- Login and logout
- Product listing and details
- Add to cart and view cart
- Sorting products by price
- Sidebar menu navigation (e.g., About link)

---

## Tech Stack / Libraries

| Library / Tool | Purpose |
|----------------|---------|
| Python `unittest` | Organize test cases and assertions |
| Selenium | Automates browser actions like click, input, and navigation |
| webdriver-manager | Automatically installs and manages ChromeDriver |
| ChromeDriver | Browser driver for Chrome automation |
| time | Adds small delays for smoother logging |

**Selenium Concepts Used:**
- WebDriver → Controls the browser
- Locators → `By.ID`, `By.CLASS_NAME`, `By.XPATH`
- Explicit Waits → `WebDriverWait` + `expected_conditions`
- Dropdown handling → `Select` class
- JavaScript execution → `execute_script` for special clicks
- Chrome Options → Incognito mode, suppress errors, disable notifications

---

## Test Cases

The project includes **10 automated tests**:

| Test # | Description |
|--------|-------------|
| 1 | Verify login functionality |
| 2 | Add product to cart |
| 3 | Open cart and verify items |
| 4 | Continue shopping navigation |
| 5 | Product details page navigation |
| 6 | Sort products by price (Low → High) |
| 7 | Open sidebar menu and check links |
| 8 | Click "About" link and verify navigation |
| 9 | Click cart icon from any page |
| 10 | Logout and verify login page |

---

## Project Setup

1. **Clone or download the repository**
2. **Install dependencies**:
```bash
pip install selenium webdriver-manager
