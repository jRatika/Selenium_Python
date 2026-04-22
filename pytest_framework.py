# Selenium Python - Pytest Framework Full Example
# Install:
# pip install pytest selenium

# Save file name as:
# test_login.py

from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

# ==================================================
# 1. Fixture -> Setup and Teardown
# ==================================================
@pytest.fixture
def driver_setup():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com")

    yield driver

    driver.quit()

# ==================================================
# 2. Test Case - Valid Login
# ==================================================
def test_valid_login(driver_setup):

    driver = driver_setup

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    assert "inventory" in driver.current_url

# ==================================================
# 3. Test Case - Invalid Login
# ==================================================
def test_invalid_login(driver_setup):

    driver = driver_setup

    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    error = driver.find_element(By.TAG_NAME, "h3").text

    assert "Epic sadface" in error

# ==================================================
# 4. Run Command:
# pytest -v test_login.py
#
# 5. Run with HTML Report:
# pytest --html=report.html
# ==================================================
