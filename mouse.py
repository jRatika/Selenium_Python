# Selenium Python - All Mouse Actions in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# Create ActionChains Object
action = ActionChains(driver)

# ==================================================
# 1. CLICK ACTION
# ==================================================
driver.get("https://demoqa.com/buttons")

single_btn = driver.find_element(By.XPATH, "//button[text()='Click Me']")
action.click(single_btn).perform()
print("Single Click Done")

time.sleep(2)

# ==================================================
# 2. DOUBLE CLICK
# ==================================================
double_btn = driver.find_element(By.ID, "doubleClickBtn")
action.double_click(double_btn).perform()
print("Double Click Done")

time.sleep(2)

# ==================================================
# 3. RIGHT CLICK
# ==================================================
right_btn = driver.find_element(By.ID, "rightClickBtn")
action.context_click(right_btn).perform()
print("Right Click Done")

time.sleep(2)

# ==================================================
# 4. MOVE TO ELEMENT (HOVER)
# ==================================================
driver.get("https://demoqa.com/menu")

menu1 = driver.find_element(By.XPATH, "//a[text()='Main Item 2']")
action.move_to_element(menu1).perform()
print("Mouse Hover Done")

time.sleep(2)

# ==================================================
# 5. DRAG AND DROP
# ==================================================
driver.get("https://demoqa.com/droppable")

source = driver.find_element(By.ID, "draggable")
target = driver.find_element(By.ID, "droppable")

action.drag_and_drop(source, target).perform()
print("Drag and Drop Done")

time.sleep(2)

# ==================================================
# 6. CLICK AND HOLD
# ==================================================
driver.get("https://demoqa.com/droppable")

box = driver.find_element(By.ID, "draggable")

action.click_and_hold(box).pause(2).release().perform()
print("Click and Hold Done")

time.sleep(2)

# ==================================================
# 7. DRAG BY OFFSET
# ==================================================
action.click_and_hold(box).move_by_offset(150, 50).release().perform()
print("Drag by Offset Done")

time.sleep(2)

# ==================================================
# 8. CHAIN MULTIPLE ACTIONS
# ==================================================
driver.get("https://demoqa.com/buttons")

btn = driver.find_element(By.ID, "doubleClickBtn")

action.move_to_element(btn).double_click().perform()
print("Move + Double Click Done")

time.sleep(2)

# ==================================================
# Close Browser
# ==================================================
driver.quit()