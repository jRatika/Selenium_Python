from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import Workbook
import os
import time

# ==================================================
# 1. Create Test Data Folder
# ==================================================
base_path = os.getcwd()
data_folder = os.path.join(base_path, "test_data")

if not os.path.exists(data_folder):
    os.makedirs(data_folder)

print("Folder Created:", data_folder)

# ==================================================
# 2. Create TXT File Automatically
# ==================================================
txt_file = os.path.join(data_folder, "sample.txt")

with open(txt_file, "w") as file:
    file.write("Name: Ratika\n")
    file.write("Role: Automation Tester\n")
    file.write("Skill: Selenium Python\n")

print("TXT File Created:", txt_file)

# ==================================================
# 3. Create Excel File Automatically
# ==================================================
excel_file = os.path.join(data_folder, "sample.xlsx")

wb = Workbook()
ws = wb.active
ws.title = "Sheet1"

ws["A1"] = "Name"
ws["B1"] = "Experience"
ws["C1"] = "Skill"

ws["A2"] = "Ratika"
ws["B2"] = "5 Years"
ws["C2"] = "Selenium Python"

wb.save(excel_file)

print("Excel File Created:", excel_file)

# ==================================================
# 4. Launch Browser
# ==================================================
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 5. Open Upload Page
# ==================================================
driver.get("https://demoqa.com/upload-download")

time.sleep(2)

# ==================================================
# 6. Upload TXT File
# ==================================================
upload = driver.find_element(By.ID, "uploadFile")
upload.send_keys(txt_file)

print("TXT File Uploaded")

time.sleep(2)

result = driver.find_element(By.ID, "uploadedFilePath").text
print("Upload Result:", result)

# ==================================================
# 7. Upload Excel File
# ==================================================
upload = driver.find_element(By.ID, "uploadFile")
upload.send_keys(excel_file)

print("Excel File Uploaded")

time.sleep(2)

result = driver.find_element(By.ID, "uploadedFilePath").text
print("Upload Result:", result)

# ==================================================
# 8. Validate Upload Success
# ==================================================
if "sample.xlsx" in result:
    print("Excel Upload Passed")
else:
    print("Upload Failed")

# ==================================================
# 9. Reusable Upload Function
# ==================================================
def upload_file(path):
    element = driver.find_element(By.ID, "uploadFile")
    element.send_keys(path)

# Example Use
upload_file(txt_file)
print("Reusable Function Upload Done")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()