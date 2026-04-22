# Selenium Python - Auto Suggestion + Search Dropdown Full Example

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Google Auto Suggestion
# ==================================================
driver.get("https://www.google.com")

time.sleep(3)

search = driver.find_element(By.NAME, "q")
search.send_keys("selenium python")

time.sleep(3)

# Get Suggestions
suggestions = driver.find_elements(
    By.XPATH,
    "//ul[@role='listbox']//li"
)

print("Total Suggestions:", len(suggestions))

for item in suggestions:
    print(item.text)

# ==================================================
# 2. Select Specific Suggestion
# ==================================================
for item in suggestions:
    if "selenium python tutorial" in item.text.lower():
        item.click()
        print("Suggestion Selected")
        break

time.sleep(3)

# ==================================================
# 3. Back to Search Page
# ==================================================
driver.back()
time.sleep(2)

# ==================================================
# 4. Keyboard Arrow Down + Enter
# ==================================================
search = driver.find_element(By.NAME, "q")
search.clear()
search.send_keys("robot framework")

time.sleep(2)

search.send_keys(Keys.ARROW_DOWN)
search.send_keys(Keys.ARROW_DOWN)
search.send_keys(Keys.ENTER)

print("Selected by Keyboard")

time.sleep(3)

# ==================================================
# 5. Dynamic Search Example (DemoQA)
# ==================================================
driver.get("https://demoqa.com/select-menu")

time.sleep(2)

input_box = driver.find_element(
    By.XPATH,
    "//input[@id='react-select-2-input']"
)

input_box.send_keys("Group 1")
input_box.send_keys(Keys.ENTER)

print("Dynamic Dropdown Selected")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()