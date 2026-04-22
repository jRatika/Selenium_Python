# Selenium Python - All Keyboard Actions in One Code

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time

# Launch Browser
driver = webdriver.Chrome()
driver.maximize_window()

# Action Class
action = ActionChains(driver)

# ==================================================
# 1. SEND KEYS (Normal Typing)
# ==================================================
driver.get("https://demoqa.com/text-box")

name = driver.find_element(By.ID, "userName")
name.send_keys("Ratika Jankar")

time.sleep(2)

# ==================================================
# 2. TAB KEY
# ==================================================
name.send_keys(Keys.TAB)

time.sleep(1)

# ==================================================
# 3. ENTER EMAIL
# ==================================================
email = driver.switch_to.active_element
email.send_keys("ratika@test.com")

time.sleep(2)

# ==================================================
# 4. TAB + ADDRESS
# ==================================================
email.send_keys(Keys.TAB)
address = driver.switch_to.active_element
address.send_keys("Mumbai India")

time.sleep(2)

# ==================================================
# 5. CTRL + A  (Select All)
# ==================================================
address.send_keys(Keys.CONTROL, "a")

time.sleep(1)

# ==================================================
# 6. CTRL + C  (Copy)
# ==================================================
address.send_keys(Keys.CONTROL, "c")

time.sleep(1)

# ==================================================
# 7. TAB TO PERMANENT ADDRESS
# ==================================================
address.send_keys(Keys.TAB)

perm_address = driver.switch_to.active_element

# ==================================================
# 8. CTRL + V (Paste)
# ==================================================
perm_address.send_keys(Keys.CONTROL, "v")

time.sleep(2)

# ==================================================
# 9. ENTER KEY (Submit)
# ==================================================
perm_address.send_keys(Keys.ENTER)

time.sleep(2)

# ==================================================
# 10. BACKSPACE
# ==================================================
name = driver.find_element(By.ID, "userName")
name.clear()
name.send_keys("Ratika123")
name.send_keys(Keys.BACKSPACE)

time.sleep(2)

# ==================================================
# 11. DELETE KEY
# ==================================================
name.send_keys(Keys.DELETE)

time.sleep(2)

# ==================================================
# 12. ESCAPE KEY
# ==================================================
name.send_keys(Keys.ESCAPE)

# ==================================================
# 13. USING ACTION CHAINS KEYBOARD
# ==================================================
action.key_down(Keys.CONTROL)\
      .send_keys("a")\
      .key_up(Keys.CONTROL)\
      .perform()

print("Keyboard Actions Completed")

time.sleep(3)

# Close Browser
driver.quit()