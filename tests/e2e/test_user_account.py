import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

class TestUserAccount(unittest.TestCase):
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

    def test_user_registration_and_login(self):
        driver = self.driver

        # 1. Go to registration page
        driver.get(f"{self.base_url}/register")

        # Verify we're on registration page
        self.assertIn("Register", driver.title)

        # Generate a unique username/email
        timestamp = int(time.time())
        username = f"testuser{timestamp}"
        email = f"test{timestamp}@example.com"
        password = "SecurePassword123!"

        # 2. Fill out registration form
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "email").send_keys(email)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "confirm_password").send_keys(password)

        # 3. Submit registration
        driver.find_element(By.ID, "register-submit").click()

        # 4. Verify successful registration & redirection to login
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "login-form"))
        )

        # 5. Log in with new credentials
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.ID, "login-submit").click()

        # 6. Verify successful login
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "user-account"))
        )

        # 7. Check user account page
        account_text = driver.find_element(By.ID, "user-account").text
        self.assertIn(username, account_text)
        self.assertIn(email, account_text)

    def test_password_reset(self):
        driver = self.driver

        # 1. Go to login page
        driver.get(f"{self.base_url}/login")

        # 2. Click forgot password
        driver.find_element(By.ID, "forgot-password").click()

        # 3. Verify we're on reset password page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "reset-password-form"))
        )

        # 4. Enter email
        driver.find_element(By.ID, "email").send_keys("test@example.com")

        # 5. Submit form
        driver.find_element(By.ID, "reset-submit").click()

        # 6. Verify confirmation message
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "reset-confirmation"))
        )

        confirmation_text = driver.find_element(By.ID, "reset-confirmation").text
        self.assertIn("password reset link", confirmation_text.lower())
