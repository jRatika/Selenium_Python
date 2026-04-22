# Selenium Python - Dynamic Web Table Handling Full Example

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.common.keys import Keys

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://demoqa.com/webtables")

# Wait for table to load
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))

time.sleep(2)

# ==================================================
# 2. Get Total Rows
# ==================================================
rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
print("Total Rows:", len(rows))

# ==================================================
# 3. Get Total Columns
# ==================================================
cols = driver.find_elements(By.XPATH, "//table/thead/tr/th")
print("Total Columns:", len(cols))

# ==================================================
# 4. Print Full Table Data
# ==================================================
table_rows = driver.find_elements(By.XPATH, "//table/tbody/tr")

for row in table_rows:
    print(row.text)

# ==================================================
# 5. Search Employee by Name
# ==================================================
search = driver.find_element(By.ID, "searchBox")
search.send_keys("Cierra")

time.sleep(2)

print("Filtered Result:")
table_data = driver.find_elements(By.XPATH, "//table/tbody/tr")
for row in table_data:
    print(row.text)

search.clear()

# ==================================================
# 6. Get Salary of Specific Employee
# ==================================================
salary = driver.find_element(
    By.XPATH,
    "//td[contains(text(), 'Cierra')]/parent::tr/td[5]"
).text

print("Cierra Salary:", salary)

# ==================================================
# 7. Click Edit by Employee Name
# ==================================================
driver.find_element(
    By.XPATH,
    "//td[contains(text(), 'Cierra')]/parent::tr//span[@title='Edit']"
).click()

print("Edit Clicked for Cierra")

time.sleep(2)

# Close Popup
driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)

# ==================================================
# 8. Delete Row by Name
# ==================================================
# Refresh to see current table state after edit
time.sleep(1)

try:
    driver.find_element(
        By.XPATH,
        "//td[contains(text(), 'Alden')]/parent::tr//span[@title='Delete']"
    ).click()
    print("Deleted Alden Row")
except:
    print("Alden Row not found (may have been already deleted)")

time.sleep(2)

# ==================================================
# 9. Loop and Find Exact Row
# ==================================================
names = driver.find_elements(
    By.XPATH,
    "//table/tbody/tr/td[1]"
)

for name in names:
    if name.text == "Kierra":
        print("Found Kierra")
        break

# ==================================================
# 10. Add New Record
# ==================================================
driver.find_element(By.ID, "addNewRecordButton").click()

time.sleep(2)

driver.find_element(By.ID, "firstName").send_keys("Ratika")
driver.find_element(By.ID, "lastName").send_keys("Jankar")
driver.find_element(By.ID, "userEmail").send_keys("ratika@test.com")
driver.find_element(By.ID, "age").send_keys("28")
driver.find_element(By.ID, "salary").send_keys("80000")
driver.find_element(By.ID, "department").send_keys("QA")

driver.find_element(By.ID, "submit").click()

print("New Row Added")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()