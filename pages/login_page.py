"""
Contains the login information.
Login Page Object - Handles all login page interactions
"""
# Import the libraries
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):
    """Page object for SauceDemo login page"""

    # Locators (using tuple format: (By.TYPE, "value"))

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_BUTTON = (
        By.XPATH, "//*[@id='login_button_container']/div/form/div[3]/h3/button")

    def __init__(self, driver):
        super().__init__(driver)  # This calls BasePage's __init__

    def open(self):
        # Navigate to BASE_URL
        self.open_url(Config.BASE_URL)

    def enter_username(self, username):
        # Use self.enter_text() from BasePage
        """
        Enter username in the username field.

        Args:
            username: Username string
        """
        self.enter_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        # Same pattern as username
        """
        Enter password in the password field.

        Args:
            password: Password string
        """
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        # Use self.click() from BasePage
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        # Combine: enter_username + enter_password + click_login
        # This is a "composite method" — makes tests cleaner
        """
        Complete login action (combination method).

        Args:
            username: Username
            password: Password
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        # Get the error text when login fails
        # Use self.get_text() from BasePage
        """
        Get error message text if login fails.

        Returns:
            Error message string
        """
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        # Check if error message is visible
        # Use self.is_element_visible() from BasePage
        """
        Check if error message is visible.

        Returns:
            True if error is displayed, False otherwise
        """
        return self.is_element_visible(self.ERROR_MESSAGE, timeout=3)

    def is_login_successful(self):
        # How do you know login worked?
        # Hint: Check if URL changed to contain "inventory"
        """
        Check if login was successful by verifying URL change.

        Returns:
            True if redirected to inventory page
        """
        current_url = self.get_current_url()
        return "inventory.html" in current_url
