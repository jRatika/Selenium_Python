# Selenium Python - Relative Locators All Concepts in One Code
# Selenium 4 Feature

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.relative_locator import locate_with
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://demoqa.com/text-box")

time.sleep(2)

# ==================================================
# 2. Find Base Element
# ==================================================
name_box = driver.find_element(By.ID, "userName")

# ==================================================
# 3. Below()
# Find email below username
# ==================================================
email_box = driver.find_element(
    locate_with(By.TAG_NAME, "input").below(name_box)
)

email_box.send_keys("ratika@test.com")

print("Below Locator Done")

# ==================================================
# 4. Above()
# Find username above email
# ==================================================
user_box = driver.find_element(
    locate_with(By.TAG_NAME, "input").above(email_box)
)

user_box.send_keys("Ratika")

print("Above Locator Done")

# ==================================================
# 5. Near()
# Find textarea near label
# ==================================================
label = driver.find_element(By.ID, "currentAddress-label")

address_box = driver.find_element(
    locate_with(By.TAG_NAME, "textarea").near(label)
)

address_box.send_keys("Mumbai India")

print("Near Locator Done")

# ==================================================
# 6. To Right Of()
# ==================================================
driver.get("https://demoqa.com/radio-button")

time.sleep(2)

yes_label = driver.find_element(
    By.XPATH,
    "//label[@for='yesRadio']"
)

impressive_label = driver.find_element(
    locate_with(By.TAG_NAME, "label").to_right_of(yes_label)
)

print("Right Of Text:", impressive_label.text)

# ==================================================
# 7. To Left Of()
# ==================================================
left_label = driver.find_element(
    locate_with(By.TAG_NAME, "label").to_left_of(impressive_label)
)

print("Left Of Text:", left_label.text)

# ==================================================
# 8. Click Relative Element
# ==================================================
impressive_label.click()

print("Clicked Relative Locator")

# ==================================================
# 9. Multiple Match Example
# ==================================================
labels = driver.find_elements(
    locate_with(By.TAG_NAME, "label").below(yes_label)
)

print("Relative Matches:", len(labels))

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()