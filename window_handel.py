# Selenium Python - All Window Handling Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# Open Website
driver.get("https://demoqa.com/browser-windows")

# ==================================================
# 1. Get Parent Window ID
# ==================================================
parent_window = driver.current_window_handle
print("Parent Window ID:", parent_window)

# ==================================================
# 2. Open New Tab
# ==================================================
driver.find_element(By.ID, "tabButton").click()

time.sleep(2)

all_windows = driver.window_handles
print("All Windows:", all_windows)

# Switch to New Tab
for window in all_windows:
    if window != parent_window:
        driver.switch_to.window(window)
        break

print("Switched to New Tab")
print("Title:", driver.title)

# Get Text from New Tab
text = driver.find_element(By.ID, "sampleHeading").text
print("Text:", text)

# Close Child Tab
driver.close()

# Back to Parent Window
driver.switch_to.window(parent_window)

time.sleep(2)

# ==================================================
# 3. Open New Window
# ==================================================
driver.find_element(By.ID, "windowButton").click()

time.sleep(2)

all_windows = driver.window_handles

for window in all_windows:
    if window != parent_window:
        driver.switch_to.window(window)
        break

print("Switched to New Window")
print("Title:", driver.title)

text = driver.find_element(By.ID, "sampleHeading").text
print("Window Text:", text)

driver.close()

# Back to Parent
driver.switch_to.window(parent_window)

time.sleep(2)

# ==================================================
# 4. Wait for Number of Windows
# ==================================================
driver.find_element(By.ID, "tabButton").click()

wait.until(EC.number_of_windows_to_be(2))

print("Second Window Opened Successfully")

# ==================================================
# 5. Switch Last Window
# ==================================================
all_windows = driver.window_handles
driver.switch_to.window(all_windows[-1])

print("Current Title:", driver.title)

driver.close()

# Back to Parent
driver.switch_to.window(parent_window)

# ==================================================
# 6. Close All Child Windows
# ==================================================
for window in driver.window_handles:
    if window != parent_window:
        driver.switch_to.window(window)
        driver.close()

driver.switch_to.window(parent_window)

# ==================================================
# 7. Current Window Info
# ==================================================
print("Current Window ID:", driver.current_window_handle)
print("Total Windows:", len(driver.window_handles))

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()