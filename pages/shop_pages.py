from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def names(self):
        return [e.text for e in self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")]

    def image_sources(self):
        images = self.driver.find_elements(By.CSS_SELECTOR, "img.inventory_item_img")
        return [e.get_attribute("src") for e in images]

    def sort_by(self, value):
        Select(self.driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value(value)

    def add_all(self):
        for button in self.driver.find_elements(By.CSS_SELECTOR, "button[id^='add-to-cart']"):
            button.click()

    def cart_count(self):
        badge = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge[0].text) if badge else 0

    def open_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    def start(self):
        self.driver.find_element(By.ID, "checkout").click()

    def fill(self, first, last, postal):
        for field, value in (("first-name", first), ("last-name", last), ("postal-code", postal)):
            self.driver.find_element(By.ID, field).send_keys(value)

    def value_of(self, field):
        return self.driver.find_element(By.ID, field).get_attribute("value")

    def finish(self):
        self.driver.find_element(By.ID, "continue").click()
        self.driver.find_element(By.ID, "finish").click()
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text
