# Selenium Python - All Web Table Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/webtables")

time.sleep(10)


# ==================================================
# 1. Total Rows
# ==================================================
rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
print("Total Rows:", len(rows))

# ==================================================
# 2. Total Columns
# ==================================================
cols = driver.find_elements(By.XPATH, "//table/thead/tr/th")
print("Total Columns:", len(cols))

# ==================================================
# 3. Print Header Names
# ==================================================
for col in cols:
    print("Header:", col.text)

# ==================================================
# 4. Print All Row Data
# ==================================================
table_rows = driver.find_elements(By.XPATH, "//table/tbody/tr")

for row in table_rows:
    print(row.text)

# ==================================================
# 5. Get Specific Cell Data
# Example: Row 1, Column 2
# ==================================================
cell = driver.find_element(
    By.XPATH,
    "(//table/tbody/tr)[1]/td[2]"
)
print("Specific Cell:", cell.text)

# ==================================================
# 6. Search Record
# ==================================================
search = driver.find_element(By.ID, "searchBox")
search.send_keys("Cierra")

time.sleep(2)

result = driver.find_element(By.XPATH, "//table/tbody").text
print("Search Result:", result)

search.clear()

# ==================================================
# 7. Click Edit Button
# ==================================================
driver.find_element(
    By.XPATH,
    "(//span[@title='Edit'])[1]"
).click()

time.sleep(2)

print("Edit Form Opened")

# Close Form
driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)

# ==================================================
# 8. Click Delete Button
# ==================================================
driver.find_element(
    By.XPATH,
    "(//span[@title='Delete'])[1]"
).click()

print("First Record Deleted")

time.sleep(2)

# ==================================================
# 9. Add New Record
# ==================================================
driver.find_element(By.ID, "addNewRecordButton").click()

time.sleep(2)

driver.find_element(By.ID, "firstName").send_keys("Ratika")
driver.find_element(By.ID, "lastName").send_keys("Jankar")
driver.find_element(By.ID, "userEmail").send_keys("ratika@test.com")
driver.find_element(By.ID, "age").send_keys("28")
driver.find_element(By.ID, "salary").send_keys("50000")
driver.find_element(By.ID, "department").send_keys("QA")

driver.find_element(By.ID, "submit").click()

print("New Record Added")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()