# Selenium Python - All Screenshot Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

# ==================================================
# 1. Create Screenshot Folder
# ==================================================
base_path = os.getcwd()
folder = os.path.join(base_path, "screenshots")

if not os.path.exists(folder):
    os.makedirs(folder)

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 2. Open Website
# ==================================================
driver.get("https://demoqa.com/text-box")

time.sleep(2)

# ==================================================
# 3. Full Page Screenshot
# ==================================================
full_path = os.path.join(folder, "full_page.png")

driver.save_screenshot(full_path)
print("Full Screenshot Saved")

time.sleep(2)

# ==================================================
# 4. Screenshot using get_screenshot_as_file()
# ==================================================
file_path = os.path.join(folder, "page2.png")

driver.get_screenshot_as_file(file_path)
print("Second Screenshot Saved")

time.sleep(2)

# ==================================================
# 5. Screenshot as PNG Binary
# ==================================================
png_data = driver.get_screenshot_as_png()
print("PNG Data Captured:", len(png_data), "bytes")

# ==================================================
# 6. Screenshot of Web Element
# ==================================================
element = driver.find_element(By.ID, "userName")

element_path = os.path.join(folder, "textbox.png")
element.screenshot(element_path)

print("Element Screenshot Saved")

time.sleep(2)

# ==================================================
# 7. Timestamp Screenshot
# ==================================================
timestamp = time.strftime("%Y%m%d_%H%M%S")
time_file = os.path.join(folder, f"error_{timestamp}.png")

driver.save_screenshot(time_file)

print("Timestamp Screenshot Saved")

# ==================================================
# 8. Screenshot After Action
# ==================================================
driver.find_element(By.ID, "userName").send_keys("Ratika")
driver.find_element(By.ID, "userEmail").send_keys("ratika@test.com")

action_file = os.path.join(folder, "filled_form.png")
driver.save_screenshot(action_file)

print("Filled Form Screenshot Saved")

# ==================================================
# 9. Auto Screenshot on Exception
# ==================================================
try:
    driver.find_element(By.ID, "wrong_id").click()
except:
    error_file = os.path.join(folder, "failure.png")
    driver.save_screenshot(error_file)
    print("Failure Screenshot Saved")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()