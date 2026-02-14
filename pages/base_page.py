"""
Base Page class - parent for all page objects.
Contains common methods used across all pages.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.config import Config
import os
from datetime import datetime


class BasePage:
    def __init__(self, driver):
        """
       Initialize base page.

       Args:
           driver: Selenium WebDriver instance
       """
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open_url(self, url):
        """Navigate to a URL"""
        self.driver.get(url)

    def find_element(self, locator):
        """
        Find a single element with explicit wait.
       Args:
           locator: Tuple of (By.TYPE, "locator_value") 
       Returns:
           WebElement if found
        """
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        """Find multiple elements"""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Click an element after waiting for it to be clickable"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        """ Clear and enter text into input field.

        Args:
            locator: Element locator
            text: Text to enter"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get text from an element"""
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=5):
        """
        Check if element is visible on page.

       Returns:
           True if visible, False otherwise
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def take_screenshot(self, name):
        """Take screenshot and save with timestamp.

       Args:
           name: Base name for screenshot file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(Config.SCREENSHOT_PATH, filename)

        # Create screenshot directory if it doesn't exist
        os.makedirs(Config.SCREENSHOT_PATH, exist_ok=True)
        self.driver.save_screenshot(filepath)
        print(f"Screenshot Saved: {filepath}")
        return filepath

    def get_page_title(self):
        """Get current page title"""
        return self.driver.title

    def get_current_url(self):
        """Get current page URL"""
        return self.driver.current_url
