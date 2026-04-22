# Selenium Python - All Wait Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

driver = webdriver.Chrome()
driver.maximize_window()

# ==========================================
# 1. IMPLICIT WAIT
# ==========================================
driver.implicitly_wait(10)  # applies globally
driver.get("https://demoqa.com/dynamic-properties")

print("Implicit Wait Applied")

# ==========================================
# 2. EXPLICIT WAIT
# ==========================================
wait = WebDriverWait(driver, 10)

try:
    visible_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Element Visible:", visible_btn.text)
except TimeoutException:
    print("Element not visible")

# ==========================================
# 3. WAIT FOR CLICKABLE
# ==========================================
clickable_btn = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)
clickable_btn.click()
print("Clicked after wait")

# ==========================================
# 4. WAIT FOR TEXT TO BE PRESENT
# ==========================================
wait.until(
    EC.text_to_be_present_in_element((By.ID, "colorChange"), "Color Change")
)
print("Text Present")

# ==========================================
# 5. WAIT FOR ALERT
# ==========================================
driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "timerAlertButton").click()

try:
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert Text:", alert.text)
    alert.accept()
except TimeoutException:
    print("No Alert")

# ==========================================
# 6. WAIT FOR FRAME
# ==========================================
driver.get("https://demoqa.com/frames")

wait.until(
    EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1"))
)
print("Switched to Frame")

driver.switch_to.default_content()

# ==========================================
# 7. WAIT FOR ELEMENT TO DISAPPEAR
# ==========================================
driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

driver.find_element(By.XPATH, "//button").click()

wait.until(
    EC.invisibility_of_element_located((By.ID, "loading"))
)
print("Loader disappeared")

# ==========================================
# 8. HARD WAIT (SLEEP)  ❌ Not recommended
# ==========================================
time.sleep(3)
print("Hard wait done")

# ==========================================
# 9. CUSTOM (FLUENT) WAIT
# ==========================================
# Python does not have direct FluentWait like Java,
# but we simulate using polling frequency

fluent_wait = WebDriverWait(driver, timeout=20, poll_frequency=2)

try:
    element = fluent_wait.until(
        EC.presence_of_element_located((By.ID, "finish"))
    )
    print("Fluent Wait Element Found:", element.text)
except TimeoutException:
    print("Element not found in Fluent Wait")

# ==========================================
# 10. CUSTOM FUNCTION WAIT
# ==========================================
def wait_for_element(driver):
    try:
        el = driver.find_element(By.ID, "finish")
        return el if el.is_displayed() else False
    except:
        return False

try:
    custom_element = WebDriverWait(driver, 10).until(wait_for_element)
    print("Custom Wait Success:", custom_element.text)
except TimeoutException:
    print("Custom Wait Failed")

# ==========================================
# Close Browser
# ==========================================
time.sleep(3)
driver.quit()