# ==========================================================
# Selenium Python - All Scroll Related Concepts in One Script
# ==========================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# -----------------------------
# Launch Browser
# -----------------------------
driver = webdriver.Chrome()
driver.maximize_window()

# Open Website
driver.get("https://www.amazon.in")
time.sleep(3)

# ==========================================================
# 1. Scroll Down by Pixels
# ==========================================================
driver.execute_script("window.scrollBy(0,500);")
time.sleep(2)

# ==========================================================
# 2. Scroll Up by Pixels
# ==========================================================
driver.execute_script("window.scrollBy(0,-300);")
time.sleep(2)

# ==========================================================
# 3. Scroll To Bottom of Page
# ==========================================================
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
time.sleep(3)

# ==========================================================
# 4. Scroll To Top of Page
# ==========================================================
driver.execute_script("window.scrollTo(0,0);")
time.sleep(2)

# ==========================================================
# 5. Scroll Till Specific Element Visible
# ==========================================================
element = driver.find_element(By.LINK_TEXT, "About Amazon")
driver.execute_script("arguments[0].scrollIntoView();", element)
time.sleep(3)

# ==========================================================
# 6. Scroll Till Element Center
# ==========================================================
driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});", element
)
time.sleep(2)

# ==========================================================
# 7. Horizontal Scroll
# ==========================================================
driver.get("https://www.w3schools.com/css/css_table.asp")
time.sleep(3)

driver.execute_script("window.scrollBy(500,0);")
time.sleep(2)

# ==========================================================
# 8. Using ActionChains Scroll to Element
# ==========================================================
driver.get("https://www.amazon.in")
time.sleep(3)

item = driver.find_element(By.LINK_TEXT, "Careers")
actions = ActionChains(driver)
actions.move_to_element(item).perform()
time.sleep(3)

# ==========================================================
# 9. Infinite Scroll (Social Media / Lazy Load Pages)
# ==========================================================
last_height = driver.execute_script(
    "return document.body.scrollHeight"
)

for i in range(3):
    driver.execute_script(
        "window.scrollTo(0, document.body.scrollHeight);"
    )
    time.sleep(3)

    new_height = driver.execute_script(
        "return document.body.scrollHeight"
    )

    if new_height == last_height:
        break

    last_height = new_height

# ==========================================================
# 10. Scroll Inside Web Element / Div
# ==========================================================
driver.get("https://www.w3schools.com/howto/howto_css_custom_scrollbar.asp")
time.sleep(3)

scroll_box = driver.find_element(By.TAG_NAME, "body")

driver.execute_script(
    "arguments[0].scrollTop = arguments[0].scrollHeight",
    scroll_box
)
time.sleep(2)

# ==========================================================
# Close Browser
# ==========================================================
driver.quit()
############################################################################################################3
# Selenium Python - All Scroll Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

# ==================================================
# 2. Scroll Down by Pixel
# ==================================================
driver.execute_script("window.scrollBy(0,500)")
print("Scrolled Down 500px")

time.sleep(2)

# ==================================================
# 3. Scroll Up by Pixel
# ==================================================
driver.execute_script("window.scrollBy(0,-300)")
print("Scrolled Up 300px")

time.sleep(2)

# ==================================================
# 4. Scroll to Bottom of Page
# ==================================================
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
print("Scrolled to Bottom")

time.sleep(2)

# ==================================================
# 5. Scroll to Top of Page
# ==================================================
driver.execute_script("window.scrollTo(0,0)")
print("Scrolled to Top")

time.sleep(2)

# ==================================================
# 6. Scroll to Specific Element
# ==================================================
element = driver.find_element(By.ID, "submit")

driver.execute_script("arguments[0].scrollIntoView();", element)
print("Scrolled to Submit Button")

time.sleep(2)

# ==================================================
# 7. Click Element After Scroll
# ==================================================
driver.execute_script("arguments[0].click();", element)
print("Clicked Submit Button")

time.sleep(2)

# ==================================================
# 8. Horizontal Scroll Example
# ==================================================
driver.get("https://the-internet.herokuapp.com/large")

time.sleep(2)

driver.execute_script("window.scrollBy(500,0)")
print("Horizontal Scroll Done")

time.sleep(2)

# ==================================================
# 9. Scroll Inside Web Element
# ==================================================
driver.get("https://demoqa.com/books")

time.sleep(2)

driver.execute_script("window.scrollBy(0,400)")
print("Inner Scroll Example")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()