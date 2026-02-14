# Represents the products after login page

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    # Locators — use F12 to find these!
    # Hint: Look for data-test attributes on each element
    # CART_ICON = (By.CSS_SELECTOR, "...")
    # CART_BADGE = (By.CSS_SELECTOR, "...")  # The number on cart icon
    # SORT_DROPDOWN = (By.CSS_SELECTOR, "...")
    CART_ICON = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    # PRODUCT_NAME = ()
    # ITEM_LOCATOR = f"//button[@data-test='add-to-cart-{PRODUCT_NAME}']"

    def __init__(self, driver):
        super().__init__(driver)

    def _build_product_locator(self, product_name, action="add-to-cart"):
        formatted_name = product_name.lower().replace(" ", "-")
        data_test_value = f"{action}-{formatted_name}"
        selector = f"[data_test='{data_test_value}']"
        return (By.CSS_SELECTOR, selector)

    def add_product_to_cart(self, product_name, action="add-to-cart"):
        # Challenge: How do you click "Add to cart" for a SPECIFIC product?
        # Hint: Each product's add button has a unique data-test like
        #       data-test="add-to-cart-sauce-labs-backpack"
        # You might need to build the locator dynamically based on product_name
        add_button_locator = self._build_product_locator(
            product_name, "add-to-cart")
        self.click(add_button_locator)
        print(f"Added '{product_name}' to cart")

    def remove_product_from_cart(self, product_name):
        remove_button_locator = self._build_product_locator(
            product_name, "remove")
        self.click(remove_button_locator)
        print(f"Removed '{product_name}' from cart")

    def get_cart_item_count(self, product_name):
        # Get the number shown on cart badge
        # Hint: self.get_text() returns a string — convert to int
        if self.is_element_visible(self.CART_BADGE, timeout=2):
            badge_text = self.get_text(self.CART_BADGE)
            return int(badge_text)
        else:
            return 0

    def click_cart(self):
        # Click the cart icon to go to cart page
        self.click(self.CART_ICON)
        print("Navigated to cart page")

    def is_product_added(self, product_name):
        remove_button_locator = self._build_product_locator(
            product_name, "remove")
        return self.is_element_visible(remove_button_locator, timeout=3)
