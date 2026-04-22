# Selenium Python - Pytest + Page Object Model + Data Driven Framework

# Install:
# pip install selenium pytest openpyxl

# ==================================================
# Project Structure
#
# project/
#   pages/login_page.py
#   tests/test_login.py
#   testdata/login.xlsx
# ==================================================

# ==================================================
# File: pages/login_page.py
# ==================================================

from selenium.webdriver.common.by import By

class LoginPage:

    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_btn = (By.ID, "login-button")
    error_msg = (By.TAG_NAME, "h3")

    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, value):
        self.driver.find_element(*self.username).send_keys(value)

    def enter_password(self, value):
        self.driver.find_element(*self.password).send_keys(value)

    def click_login(self):
        self.driver.find_element(*self.login_btn).click()

    def login(self, user, pwd):
        self.enter_username(user)
        self.enter_password(pwd)
        self.click_login()

    def get_error(self):
        return self.driver.find_element(*self.error_msg).text


# ==================================================
# File: tests/test_login.py
# ==================================================

import pytest
from selenium import webdriver
from openpyxl import Workbook, load_workbook
import os
import time

from pages.login_page import LoginPage


# ==================================================
# Create Excel Test Data
# ==================================================
excel_file = "login.xlsx"

if not os.path.exists(excel_file):

    wb = Workbook()
    ws = wb.active

    ws["A1"] = "username"
    ws["B1"] = "password"

    ws["A2"] = "standard_user"
    ws["B2"] = "secret_sauce"

    ws["A3"] = "wrong_user"
    ws["B3"] = "wrong_pass"

    wb.save(excel_file)


# ==================================================
# Read Excel Data
# ==================================================
def get_test_data():

    wb = load_workbook(excel_file)
    ws = wb.active

    data = []

    for row in range(2, ws.max_row + 1):
        user = ws.cell(row=row, column=1).value
        pwd = ws.cell(row=row, column=2).value
        data.append((user, pwd))

    return data


# ==================================================
# Pytest Fixture
# ==================================================
@pytest.fixture
def setup():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com")

    yield driver

    driver.quit()


# ==================================================
# Parametrize Test
# ==================================================
@pytest.mark.parametrize("username,password", get_test_data())
def test_login(setup, username, password):

    driver = setup
    login = LoginPage(driver)

    login.login(username, password)

    time.sleep(2)

    if username == "standard_user":
        assert "inventory" in driver.current_url
    else:
        assert "Epic sadface" in login.get_error()


# ==================================================
# Run Command
# pytest -v
# pytest -n 2
# ==================================================