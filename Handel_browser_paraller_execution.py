# Selenium Python - Headless Browser + Parallel Execution Full Example
# Install:
# pip install selenium pytest pytest-xdist

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# ==================================================
# 1. Headless Chrome Setup
# ==================================================
chrome_options = Options()

#chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

# Launch Headless Browser
driver = webdriver.Chrome(options=chrome_options)

# ==================================================
# 2. Open Website
# ==================================================
driver.get("https://www.saucedemo.com")

print("Page Title:", driver.title)

# ==================================================
# 3. Perform Login in Headless Mode
# ==================================================
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(2)

# ==================================================
# 4. Validation
# ==================================================
if "inventory" in driver.current_url:
    print("Headless Login Passed")
else:
    print("Headless Login Failed")

# ==================================================
# 5. Screenshot in Headless
# ==================================================
driver.save_screenshot("headless_result.png")
print("Screenshot Saved")

# ==================================================
# Close Browser
# ==================================================
driver.quit()


# ==================================================
# PARALLEL EXECUTION USING PYTEST
# Save below in test_login.py
# ==================================================


import pytest
from selenium import webdriver

def test_google():
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    driver.quit()

def test_bing():
    driver = webdriver.Chrome()
    driver.get("https://www.bing.com")
    assert "Bing" in driver.title
    driver.quit()


# ==================================================
# Run Parallel Command:
#
# pytest -n 2 -v
#
# -n 2 means run 2 tests parallel
# ==================================================