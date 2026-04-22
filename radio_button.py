# Selenium Python - Radio Button Concepts (All in One Example)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup Driver
driver = webdriver.Chrome()
driver.maximize_window()

# Open Demo Page
driver.get("https://demoqa.com/radio-button")

wait = WebDriverWait(driver, 10)

# -------------------------------
# 1. Find All Radio Buttons
# -------------------------------
radio_buttons = driver.find_elements(By.XPATH, "//input[@type='radio']")
print("Total Radio Buttons:", len(radio_buttons))

# -------------------------------
# 2. Click YES Radio Button
# -------------------------------
yes_radio = driver.find_element(By.XPATH, "//label[@for='yesRadio']")
yes_radio.click()
print("Clicked YES")

# Verify Selected Result
result = driver.find_element(By.CLASS_NAME, "text-success").text
print("Selected:", result)

time.sleep(2)

# -------------------------------
# 3. Click IMPRESSIVE Radio Button
# -------------------------------
impressive_radio = driver.find_element(By.XPATH, "//label[@for='impressiveRadio']")
impressive_radio.click()
print("Clicked Impressive")

result = driver.find_element(By.CLASS_NAME, "text-success").text
print("Selected:", result)

time.sleep(2)

# -------------------------------
# 4. Check if Radio is Selected
# -------------------------------
yes_input = driver.find_element(By.ID, "yesRadio")
print("YES Selected?:", yes_input.is_selected())

# -------------------------------
# 5. Check if Radio is Enabled
# -------------------------------
no_input = driver.find_element(By.ID, "noRadio")
print("NO Enabled?:", no_input.is_enabled())

# -------------------------------
# 6. Disabled Radio Button Check
# -------------------------------
if not no_input.is_enabled():
    print("NO Radio Button is Disabled")

# -------------------------------
# 7. Select Radio Using Loop
# -------------------------------
labels = driver.find_elements(By.XPATH, "//label[@class='custom-control-label']")

for label in labels:
    text = label.text
    if text == "Yes":
        label.click()
        print("Selected by Loop:", text)
        break

time.sleep(2)

# -------------------------------
# 8. Validate Only One Selected
# -------------------------------
all_inputs = driver.find_elements(By.XPATH, "//input[@type='radio']")
count = 0

for radio in all_inputs:
    if radio.is_selected():
        count += 1

print("Total Selected Radio Buttons:", count)

# -------------------------------
# 9. JavaScript Click (If Normal Click Fails)
# -------------------------------
driver.execute_script("arguments[0].click();", impressive_radio)
print("Clicked using JavaScript")

time.sleep(2)

# -------------------------------
# 10. Get Attribute Value
# -------------------------------
value = yes_input.get_attribute("id")
print("Attribute ID:", value)

# -------------------------------
# Close Browser
# -------------------------------
time.sleep(3)
driver.quit()