import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

class TestCheckoutFlow(unittest.TestCase):
    def setUp(self):
        # Use headless mode for CI environments
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')

        # Set up Selenium WebDriver
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(10)

        # Base URL - get from environment or use default
        self.base_url = os.environ.get('TEST_BASE_URL', 'http://localhost:5000')

    def tearDown(self):
        self.driver.quit()

    def test_full_checkout_process(self):
        driver = self.driver

        # 1. Go to homepage
        driver.get(self.base_url)
        self.assertIn("E-commerce Store", driver.title)

        # 2. Browse products and add to cart
        driver.find_element(By.CSS_SELECTOR, '.product-card a').click()

        # On product detail page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "product-details"))
        )

        # Add to cart
        driver.find_element(By.ID, "add-to-cart").click()

        # Verify product added to cart
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element((By.ID, "cart-count"), "1")
        )

        # 3. Go to cart
        driver.find_element(By.ID, "cart-icon").click()

        # Verify we're on cart page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "shopping-cart"))
        )

        # 4. Proceed to checkout
        driver.find_element(By.ID, "proceed-to-checkout").click()

        # Verify we're on the checkout page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "checkout-form"))
        )

        # 5. Fill out shipping information
        driver.find_element(By.ID, "name").send_keys("Test User")
        driver.find_element(By.ID, "email").send_keys("test@example.com")
        driver.find_element(By.ID, "address").send_keys("123 Test St")
        driver.find_element(By.ID, "city").send_keys("Test City")
        driver.find_element(By.ID, "zip").send_keys("12345")

        # 6. Fill out payment information
        driver.find_element(By.ID, "card-number").send_keys("4242424242424242")
        driver.find_element(By.ID, "card-expiry").send_keys("12/25")
        driver.find_element(By.ID, "card-cvc").send_keys("123")

        # 7. Submit order
        driver.find_element(By.ID, "place-order").click()

        # 8. Verify order confirmation
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "order-confirmation"))
        )

        confirmation_text = driver.find_element(By.ID, "order-confirmation").text
        self.assertIn("Thank you for your order", confirmation_text)
        self.assertIn("order has been placed", confirmation_text)
