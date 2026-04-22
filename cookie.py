# Selenium Python - All Cookies Handling Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# ==================================================
# 1. Open Website
# ==================================================
driver.get("https://www.google.com")

time.sleep(3)

# ==================================================
# 2. Get All Cookies
# ==================================================
all_cookies = driver.get_cookies()

print("Total Cookies:", len(all_cookies))

for cookie in all_cookies:
    print(cookie)

# ==================================================
# 3. Get Specific Cookie by Name
# ==================================================
cookie = driver.get_cookie("NID")

print("Specific Cookie:", cookie)

# ==================================================
# 4. Add New Cookie
# ==================================================
new_cookie = {
    "name": "test_cookie",
    "value": "ratika123"
}

driver.add_cookie(new_cookie)

print("New Cookie Added")

time.sleep(2)

# ==================================================
# 5. Verify Added Cookie
# ==================================================
added_cookie = driver.get_cookie("test_cookie")
print("Added Cookie:", added_cookie)

# ==================================================
# 6. Delete Specific Cookie
# ==================================================
driver.delete_cookie("test_cookie")

print("Specific Cookie Deleted")

time.sleep(2)

# ==================================================
# 7. Delete All Cookies
# ==================================================
driver.delete_all_cookies()

print("All Cookies Deleted")

# ==================================================
# 8. Verify Cookie Count
# ==================================================
after_delete = driver.get_cookies()
print("Cookies After Delete:", len(after_delete))

# ==================================================
# 9. Reopen Site After Delete
# ==================================================
driver.refresh()

time.sleep(3)

# ==================================================
# Close Browser
# ==================================================
driver.quit()