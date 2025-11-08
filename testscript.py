from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Initialize WebDriver
driver = webdriver.Chrome()

# Open login page
driver.get("https://example.com/login")

# --- Test with valid credentials ---
driver.find_element(By.ID, "username").send_keys("valid_user")
driver.find_element(By.ID, "password").send_keys("valid_pass")
driver.find_element(By.ID, "loginButton").click()
time.sleep(2)
assert "Dashboard" in driver.title
print(" Valid login test passed.")

# --- Test with invalid credentials ---
driver.find_element(By.ID, "username").send_keys("invalid_user")
driver.find_element(By.ID, "password").send_keys("wrong_pass")
driver.find_element(By.ID, "loginButton").click()
time.sleep(2)
assert "Invalid credentials" in driver.page_source
print(" Invalid login test failed as expected.")

driver.quit()
