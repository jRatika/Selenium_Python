# Selenium Python - Data Driven Testing with Excel
# Install:
# pip install openpyxl selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import Workbook, load_workbook
import os
import time

# ==================================================
# 1. Create Excel File Automatically
# ==================================================
file_name = "login_data.xlsx"

if not os.path.exists(file_name):

    wb = Workbook()
    ws = wb.active
    ws.title = "LoginData"

    # Headers
    ws["A1"] = "Username"
    ws["B1"] = "Password"

    # Test Data
    ws["A2"] = "standard_user"
    ws["B2"] = "secret_sauce"

    ws["A3"] = "wrong_user"
    ws["B3"] = "wrong_pass"

    wb.save(file_name)

print("Excel File Ready")

# ==================================================
# 2. Read Excel Data
# ==================================================
wb = load_workbook(file_name)
ws = wb["LoginData"]

# ==================================================
# 3. Launch Browser
# ==================================================
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 4. Loop Through Excel Rows
# ==================================================
for row in range(2, ws.max_row + 1):

    username = ws.cell(row=row, column=1).value
    password = ws.cell(row=row, column=2).value

    driver.get("https://www.saucedemo.com")

    time.sleep(2)

    # Enter Login Data
    driver.find_element(By.ID, "user-name").clear()
    driver.find_element(By.ID, "user-name").send_keys(username)

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    # ==================================================
    # 5. Validate Result
    # ==================================================
    if "inventory" in driver.current_url:
        result = "PASS"
        print(username, "Login Passed")

        driver.back()

    else:
        result = "FAIL"
        print(username, "Login Failed")

    # Write Result to Excel
    ws.cell(row=row, column=3).value = result

# ==================================================
# 6. Save Excel Result
# ==================================================
wb.save(file_name)

print("Result Written in Excel")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()