# Selenium Python - All Alert Handling Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open Demo Site
driver.get("https://demoqa.com/alerts")

wait = WebDriverWait(driver, 10)

# ==================================================
# 1. SIMPLE ALERT -> Accept
# ==================================================
driver.find_element(By.ID, "alertButton").click()

alert = driver.switch_to.alert
print("Simple Alert Text:", alert.text)
alert.accept()

time.sleep(2)

# ==================================================
# 2. TIMER ALERT -> Wait + Accept
# ==================================================
driver.find_element(By.ID, "timerAlertButton").click()

wait.until(EC.alert_is_present())

alert = driver.switch_to.alert
print("Timer Alert Text:", alert.text)
alert.accept()

time.sleep(2)

# ==================================================
# 3. CONFIRM ALERT -> Accept
# ==================================================
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirm Alert Text:", alert.text)
alert.accept()

result = driver.find_element(By.ID, "confirmResult").text
print("Result After Accept:", result)

time.sleep(2)

# ==================================================
# 4. CONFIRM ALERT -> Dismiss
# ==================================================
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
alert.dismiss()

result = driver.find_element(By.ID, "confirmResult").text
print("Result After Dismiss:", result)

time.sleep(2)

# ==================================================
# 5. PROMPT ALERT -> Send Text + Accept
# ==================================================
driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Prompt Alert Text:", alert.text)

alert.send_keys("Ratika")
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Prompt Result:", result)

time.sleep(2)

# ==================================================
# 6. HANDLE NO ALERT SAFELY
# ==================================================
try:
    alert = driver.switch_to.alert
    print(alert.text)
except:
    print("No Alert Present")

# ==================================================
# 7. REUSABLE FUNCTION
# ==================================================
def handle_alert_accept():
    try:
        wait.until(EC.alert_is_present())
        driver.switch_to.alert.accept()
        print("Alert Accepted")
    except:
        print("No Alert")

# Example Use
driver.find_element(By.ID, "alertButton").click()
handle_alert_accept()

time.sleep(2)

# ==================================================
# Close Browser
# ==================================================
driver.quit()