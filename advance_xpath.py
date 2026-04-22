# Selenium Python - Advanced XPath All Concepts in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://demoqa.com/text-box")

time.sleep(2)

# ==================================================
# 2. Basic XPath
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[@id='userName']"
).send_keys("Ratika")

print("Basic XPath Done")

# ==================================================
# 3. Contains
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[contains(@placeholder,'name')]"
)

print("Contains XPath Done")

# ==================================================
# 4. Starts-with
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[starts-with(@id,'user')]"
)

print("Starts-with XPath Done")

# ==================================================
# 5. Text()
# ==================================================
driver.find_element(
    By.XPATH,
    "//label[text()='Full Name']"
)

print("Text XPath Done")

# ==================================================
# 6. AND Condition
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[@id='userName' and @type='text']"
)

print("AND XPath Done")

# ==================================================
# 7. OR Condition
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[@id='wrong' or @id='userName']"
)

print("OR XPath Done")

# ==================================================
# 8. Parent
# ==================================================
parent = driver.find_element(
    By.XPATH,
    "//input[@id='userName']/parent::div"
)

print("Parent XPath:", parent.tag_name)

# ==================================================
# 9. Child
# ==================================================
child = driver.find_element(
    By.XPATH,
    "//form/child::div[1]"
)

print("Child XPath:", child.tag_name)

# ==================================================
# 10. Following-Sibling
# ==================================================
driver.find_element(
    By.XPATH,
    "//label[text()='Full Name']/following-sibling::input"
)

print("Following-Sibling Done")

# ==================================================
# 11. Preceding-Sibling
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[@id='userName']/preceding-sibling::label"
)

print("Preceding-Sibling Done")

# ==================================================
# 12. Ancestor
# ==================================================
ancestor = driver.find_element(
    By.XPATH,
    "//input[@id='userName']/ancestor::form"
)

print("Ancestor:", ancestor.tag_name)

# ==================================================
# 13. Descendant
# ==================================================
driver.find_element(
    By.XPATH,
    "//form/descendant::input[@id='userEmail']"
)

print("Descendant Done")

# ==================================================
# 14. Indexing
# ==================================================
driver.find_element(
    By.XPATH,
    "(//input)[2]"
)

print("Index XPath Done")

# ==================================================
# 15. Last()
# ==================================================
driver.find_element(
    By.XPATH,
    "(//input)[last()]"
)

print("Last XPath Done")

# ==================================================
# 16. Position()
# ==================================================
driver.find_element(
    By.XPATH,
    "(//input)[position()=3]"
)

print("Position XPath Done")

# ==================================================
# 17. Normalize-space()
# ==================================================
driver.find_element(
    By.XPATH,
    "//label[normalize-space()='Full Name']"
)

print("Normalize-space Done")

# ==================================================
# 18. Multiple Attributes
# ==================================================
driver.find_element(
    By.XPATH,
    "//input[@type='email' and contains(@placeholder,'name')]"
)

print("Multiple Attributes Done")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()