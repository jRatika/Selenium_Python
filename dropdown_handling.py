# Selenium Python - All Dropdown Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/select-menu")

time.sleep(2)

# ==========================================
# 1. Select by Visible Text
# ==========================================
dropdown = Select(driver.find_element(By.ID, "oldSelectMenu"))
dropdown.select_by_visible_text("Purple")
print("Selected by Text")

time.sleep(2)

# ==========================================
# 2. Select by Value
# ==========================================
dropdown.select_by_value("4")
print("Selected by Value")

time.sleep(2)

# ==========================================
# 3. Select by Index
# ==========================================
dropdown.select_by_index(2)
print("Selected by Index")

time.sleep(2)

# ==========================================
# 4. Get All Options
# ==========================================
options = dropdown.options

for option in options:
    print(option.text)

# ==========================================
# 5. First Selected Option
# ==========================================
print("Selected:", dropdown.first_selected_option.text)

# ==========================================
# 6. Is Multiple Select?
# ==========================================
print("Is Multi Select:", dropdown.is_multiple)

# ==========================================
# Close Browser
# ==========================================
time.sleep(3)
driver.quit()