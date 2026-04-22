# Selenium Python - Frames / iFrame All Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://demoqa.com/frames")

wait = WebDriverWait(driver, 10)

# ==========================================
# 1. Total Frames Count
# ==========================================
frames = driver.find_elements(By.TAG_NAME, "iframe")
print("Total Frames:", len(frames))

# ==========================================
# 2. Switch to Frame by ID
# ==========================================
driver.switch_to.frame("frame1")

text1 = driver.find_element(By.ID, "sampleHeading").text
print("Frame1 Text:", text1)

# Come back to Main Page
driver.switch_to.default_content()

time.sleep(2)

# ==========================================
# 3. Switch to Frame by WebElement
# ==========================================
frame2 = driver.find_element(By.ID, "frame2")
driver.switch_to.frame(frame2)

text2 = driver.find_element(By.ID, "sampleHeading").text
print("Frame2 Text:", text2)

# Back to Main Page
driver.switch_to.default_content()

time.sleep(2)

# ==========================================
# 4. Switch to Frame by Index
# ==========================================
driver.switch_to.frame(0)

text3 = driver.find_element(By.ID, "sampleHeading").text
print("Frame by Index Text:", text3)

driver.switch_to.default_content()

time.sleep(2)

# ==========================================
# 5. Nested Frame Example
# ==========================================
driver.get("https://demoqa.com/nestedframes")

# Parent Frame
driver.switch_to.frame(driver.find_element(By.ID, "frame1"))
parent_text = driver.find_element(By.TAG_NAME, "body").text
print("Parent Frame Text:", parent_text)

# Child Frame inside Parent
driver.switch_to.frame(0)

child_text = driver.find_element(By.TAG_NAME, "p").text
print("Child Frame Text:", child_text)

# Back to Parent
driver.switch_to.parent_frame()

# Back to Main Page
driver.switch_to.default_content()

time.sleep(2)

# ==========================================
# 6. Handle NoSuchFrame Safely
# ==========================================
try:
    driver.switch_to.frame("wrongframe")
except Exception as e:
    print("Frame Not Found")

# ==========================================
# 7. Wait for Frame and Switch
# ==========================================
driver.get("https://demoqa.com/frames")

wait.until(
    EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1"))
)

text4 = driver.find_element(By.ID, "sampleHeading").text
print("Wait Frame Text:", text4)

driver.switch_to.default_content()

# ==========================================
# Close Browser
# ==========================================
time.sleep(3)
driver.quit()