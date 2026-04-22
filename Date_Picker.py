# Selenium Python - All Date Picker Handling Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://demoqa.com/date-picker")

time.sleep(2)

# ==================================================
# 2. Select Date by Typing in Input Box
# ==================================================
date_box = driver.find_element(By.ID, "datePickerMonthYearInput")

date_box.clear()
date_box.send_keys("04/25/2026")
date_box.send_keys("\n")

print("Date Entered by Typing")

time.sleep(2)

# ==================================================
# 3. Select Date from Calendar Popup
# Example: 15 August 2027
# ==================================================
date_box.click()

time.sleep(2)

# Select Month
month = Select(driver.find_element(By.CLASS_NAME, "react-datepicker__month-select"))
month.select_by_visible_text("August")

# Select Year
year = Select(driver.find_element(By.CLASS_NAME, "react-datepicker__year-select"))
year.select_by_visible_text("2027")

time.sleep(2)

# Select Day
driver.find_element(
    By.XPATH,
    "//div[contains(@class,'react-datepicker__day') and text()='15']"
).click()

print("Calendar Date Selected")

time.sleep(2)

# ==================================================
# 4. Get Selected Date Value
# ==================================================
selected_date = driver.find_element(
    By.ID, "datePickerMonthYearInput"
).get_attribute("value")

print("Selected Date:", selected_date)

# ==================================================
# 5. Date and Time Picker
# ==================================================
datetime_box = driver.find_element(By.ID, "dateAndTimePickerInput")

datetime_box.click()

time.sleep(2)

# Select Date = 20
driver.find_element(
    By.XPATH,
    "//div[contains(@class,'react-datepicker__day') and text()='20']"
).click()

time.sleep(2)

# Select Time = 10:30
driver.find_element(By.XPATH, "//li[text()='10:30']").click()

print("Date Time Selected")

time.sleep(2)

# ==================================================
# 6. Use JavaScript to Set Date
# ==================================================
driver.execute_script(
    "arguments[0].value='05/10/2028';",
    date_box
)

print("Date Set by JavaScript")

time.sleep(2)

# ==================================================
# 7. Validate Final Date
# ==================================================
final_date = date_box.get_attribute("value")
print("Final Date:", final_date)

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()