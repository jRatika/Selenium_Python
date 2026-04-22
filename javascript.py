# Selenium Python - JavaScript Executor All Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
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
# 2. Enter Text using JavaScript
# ==================================================
name = driver.find_element(By.ID, "userName")

driver.execute_script(
    "arguments[0].value='Ratika Jankar';",
    name
)

print("Text Entered by JS")

time.sleep(2)

# ==================================================
# 3. Click Element using JavaScript
# ==================================================
submit = driver.find_element(By.ID, "submit")

driver.execute_script(
    "arguments[0].click();",
    submit
)

print("Clicked by JS")

time.sleep(2)

# ==================================================
# 4. Scroll Down by Pixel
# ==================================================
driver.execute_script("window.scrollBy(0,500)")
print("Scroll Down Done")

time.sleep(2)

# ==================================================
# 5. Scroll to Top
# ==================================================
driver.execute_script("window.scrollTo(0,0)")
print("Scroll Top Done")

time.sleep(2)

# ==================================================
# 6. Scroll to Element
# ==================================================
email = driver.find_element(By.ID, "userEmail")

driver.execute_script(
    "arguments[0].scrollIntoView();",
    email
)

print("Scrolled to Element")

time.sleep(2)

# ==================================================
# 7. Highlight Element
# ==================================================
driver.execute_script(
    "arguments[0].style.border='3px solid red';",
    email
)

print("Element Highlighted")

time.sleep(2)

# ==================================================
# 8. Get Page Title
# ==================================================
title = driver.execute_script("return document.title;")
print("Page Title:", title)

# ==================================================
# 9. Get URL
# ==================================================
url = driver.execute_script("return document.URL;")
print("Current URL:", url)

# ==================================================
# 10. Refresh Page
# ==================================================
driver.execute_script("history.go(0);")
print("Page Refreshed")

time.sleep(2)

# ==================================================
# 11. Generate Alert
# ==================================================
driver.execute_script("alert('JS Alert Message');")

time.sleep(2)

alert = driver.switch_to.alert
print("Alert Text:", alert.text)
alert.accept()

# ==================================================
# 12. Zoom Page
# ==================================================
driver.execute_script("document.body.style.zoom='80%'")
print("Zoom Changed")

time.sleep(2)

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()