import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

LOG_FILE = "test_results.txt"

def log(msg):
    print(f"[TEST LOG] {msg}")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[TEST LOG] {msg}\n")
    time.sleep(1.2)  # smoother visible transitions


class SauceDemoTests(unittest.TestCase):
    def setUp(self):
        chrome_options = Options()
        # Basic browser options
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--incognito")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-extensions")
        
        # Suppress background errors / telemetry
        chrome_options.add_argument("--disable-background-networking")
        chrome_options.add_argument("--disable-sync")
        chrome_options.add_argument("--disable-background-timer-throttling")
        chrome_options.add_argument("--disable-client-side-phishing-detection")
        chrome_options.add_argument("--disable-component-update")
        chrome_options.add_argument("--disable-default-apps")
        chrome_options.add_argument("--disable-hang-monitor")
        chrome_options.add_argument("--disable-prompt-on-repost")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        chrome_options.add_argument("--disable-features=TranslateUI,BlinkGenPropertyTrees")
        chrome_options.add_argument("--metrics-recording-only")
        chrome_options.add_argument("--safebrowsing-disable-auto-update")
        chrome_options.add_argument("--enable-automation")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging", "enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)

        # Preferences
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "safebrowsing.enabled": False,
            "profile.block_third_party_cookies": True
        }
        chrome_options.add_experimental_option("prefs", prefs)

        # Initialize driver
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), 
            options=chrome_options
        )
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)

        log("\n------------------------------")
        log("Setting up browser session in incognito mode with suppressed DevTools errors...")
        self.driver.get("https://www.saucedemo.com/")

        log("Logging in with valid credentials...")
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
        log("Login successful!\n")

    # --- All your tests below ---
    def test_1_verify_login(self):
        log("Verifying login success...")
        title = self.driver.find_element(By.CLASS_NAME, "title").text
        log(f"Page title found: {title}")
        self.assertEqual(title, "Products")

    def test_2_add_to_cart(self):
        log("Adding first product to cart...")
        add_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Add to cart']")))
        add_button.click()
        log("Item added to cart.")
        cart_count = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        log(f"Cart count after adding: {cart_count}")
        self.assertEqual(cart_count, "1")

    def test_3_open_cart(self):
        log("Opening cart page...")
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        cart_header = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title"))).text
        log(f"Cart page header: {cart_header}")
        self.assertEqual(cart_header, "Your Cart")

    def test_4_continue_shopping(self):
        log("Opening cart page before continuing shopping...")
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        log("Clicking 'Continue Shopping'...")
        self.wait.until(EC.element_to_be_clickable((By.ID, "continue-shopping"))).click()
        self.wait.until(EC.text_to_be_present_in_element((By.CLASS_NAME, "title"), "Products"))
        log("Returned to product page.")
        self.assertEqual(self.driver.find_element(By.CLASS_NAME, "title").text, "Products")

    def test_5_product_details(self):
        log("Opening product details page...")
        first_product = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "inventory_item_name")))
        product_name = first_product.text
        first_product.click()
        log(f"Opened product: {product_name}")
        back_button = self.driver.find_element(By.ID, "back-to-products")
        self.assertTrue(back_button.is_displayed())
        back_button.click()
        log("Returned to product list.")

    def test_6_sort_dropdown(self):
        log("Testing sort dropdown...")
        sort_dropdown = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container")))
        Select(sort_dropdown).select_by_value("lohi")
        log("Selected 'Price: Low to High'")
        prices = [float(p.text.replace("$", "")) for p in self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")]
        log(f"Prices after sorting: {prices}")
        self.assertEqual(prices, sorted(prices))

    def test_7_open_menu(self):
        log("Opening burger menu...")
        menu_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
        menu_btn.click()
        self.wait.until(EC.visibility_of_element_located((By.ID, "inventory_sidebar_link")))
        log("Menu opened successfully.")
        self.assertTrue(self.driver.find_element(By.ID, "inventory_sidebar_link").is_displayed())

    def test_8_about_link(self):
        log("Opening 'About' link from sidebar...")
        menu_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
        menu_btn.click()
        about_link = self.wait.until(EC.element_to_be_clickable((By.ID, "about_sidebar_link")))
        log("Clicking 'About' link...")
        self.driver.execute_script("arguments[0].click();", about_link)
        self.wait.until(lambda d: "saucelabs.com" in d.current_url)
        log("Navigated to About page (Sauce Labs).")
        self.driver.back()
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
        log("Returned to product page.")

    def test_9_cart_icon(self):
        log("Clicking cart icon...")
        cart_icon = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
        cart_icon.click()
        self.assertIn("cart", self.driver.current_url)
        log("Cart icon test passed.")

    def test_10_logout(self):
        log("Testing logout sequence...")
        menu_button = self.wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
        menu_button.click()
        logout_link = self.wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
        logout_link.click()
        log("Clicked logout link.")
        login_button = self.wait.until(EC.presence_of_element_located((By.ID, "login-button")))
        log("Logout successful!")
        self.assertTrue(login_button.is_displayed())

    def tearDown(self):
        log("Closing browser...\n")
        self.driver.quit()


# --- Custom result class for logging ---
class FileTestResult(unittest.TextTestResult):
    def addSuccess(self, test):
        super().addSuccess(test)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"✅ PASSED: {test.id()}\n")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"❌ FAILED: {test.id()} - {err[1]}\n")

    def addError(self, test, err):
        super().addError(test, err)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"⚠️ ERROR: {test.id()} - {err[1]}\n")


if __name__ == "__main__":
    open(LOG_FILE, "w", encoding="utf-8").write("=== SAUCE DEMO SELENIUM TEST RESULTS ===\n")
    runner = unittest.TextTestRunner(verbosity=2, resultclass=FileTestResult)
    unittest.main(testRunner=runner)
