# Selenium Python - Multiple Windows / Tabs Advanced Handling

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# ==================================================
# 1. Open Main Website
# ==================================================
driver.get("https://demoqa.com/browser-windows")

time.sleep(2)

# ==================================================
# 2. Store Parent Window
# ==================================================
parent_window = driver.current_window_handle
print("Parent Window:", parent_window)

# ==================================================
# 3. Open New Tab
# ==================================================
driver.find_element(By.ID, "tabButton").click()

wait.until(EC.number_of_windows_to_be(2))

all_windows = driver.window_handles

# ==================================================
# 4. Switch to Child Window
# ==================================================
for window in all_windows:
    if window != parent_window:
        driver.switch_to.window(window)
        break

print("Child Title:", driver.title)

text = driver.find_element(By.ID, "sampleHeading").text
print("Child Text:", text)

time.sleep(2)

# ==================================================
# 5. Close Child Window
# ==================================================
driver.close()

# Back to Parent
driver.switch_to.window(parent_window)

# ==================================================
# 6. Open New Window
# ==================================================
driver.find_element(By.ID, "windowButton").click()

wait.until(EC.number_of_windows_to_be(2))

new_windows = driver.window_handles

# ==================================================
# 7. Switch Last Window
# ==================================================
driver.switch_to.window(new_windows[-1])

print("New Window Title:", driver.title)

time.sleep(2)

# ==================================================
# 8. Close All Child Windows
# ==================================================
for win in driver.window_handles:
    if win != parent_window:
        driver.switch_to.window(win)
        driver.close()

driver.switch_to.window(parent_window)

# ==================================================
# 9. Open Multiple Tabs using JavaScript
# ==================================================
driver.execute_script("window.open('https://www.google.com');")
driver.execute_script("window.open('https://www.bing.com');")

time.sleep(2)

print("Total Windows:", len(driver.window_handles))

# ==================================================
# 10. Loop All Windows
# ==================================================
for win in driver.window_handles:
    driver.switch_to.window(win)
    print("Title:", driver.title)

# ==================================================
# 11. Return Parent Window
# ==================================================
driver.switch_to.window(parent_window)
print("Back to Parent")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()