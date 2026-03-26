import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

class TestUserFlow(unittest.TestCase):
    def setUp(self):
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        self.driver = webdriver.Chrome(options=chrome_options)
        self.base_url = "http://localhost:5000"

    def tearDown(self):
        self.driver.quit()

    def test_navigation_flow(self):
        """Test basic user navigation flow"""
        # This is a placeholder - in real execution it needs a running server
        self.driver.get(self.base_url)
        self.assertIn("Welcome", self.driver.title)

        # Find and click navigation link
        about_link = self.driver.find_element(By.LINK_TEXT, "About")
        about_link.click()
        time.sleep(1)

        # Verify we're on the about page
        self.assertIn("About", self.driver.title)

if __name__ == '__main__':
    unittest.main()
