# Selenium Python - All Download File Handling Concepts

from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time

# ==================================================
# 1. Create Custom Download Folder
# ==================================================
download_path = os.path.abspath("downloads")

if not os.path.exists(download_path):
    os.makedirs(download_path)

print("Download Folder:", download_path)

# ==================================================
# 2. Chrome Options for Auto Download
# ==================================================
options = webdriver.ChromeOptions()

prefs = {
    "download.default_directory": download_path,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}

options.add_experimental_option("prefs", prefs)

# Launch Browser
driver = webdriver.Chrome(options=options)
driver.maximize_window()

# ==================================================
# 3. Open Website
# ==================================================
driver.get("https://demoqa.com/upload-download")

time.sleep(2)

# ==================================================
# 4. Click Download Button
# ==================================================
driver.find_element(By.ID, "downloadButton").click()

print("Download Started")

time.sleep(5)

# ==================================================
# 5. Verify File Downloaded
# ==================================================
files = os.listdir(download_path)
print("Downloaded Files:", files)

if len(files) > 0:
    print("Download Successful")
else:
    print("Download Failed")

# ==================================================
# 6. Verify Specific File Exists
# ==================================================
expected_file = "sampleFile.jpeg"

if expected_file in files:
    print("Expected File Found:", expected_file)
else:
    print("Expected File Not Found")

# ==================================================
# 7. Get Latest Downloaded File
# ==================================================
latest_file = max(
    [os.path.join(download_path, f) for f in files],
    key=os.path.getctime
)

print("Latest Downloaded File:", latest_file)

# ==================================================
# 8. Check File Size
# ==================================================
size = os.path.getsize(latest_file)
print("File Size (bytes):", size)

# ==================================================
# 9. Delete Downloaded Files (Cleanup)
# ==================================================
for file in files:
    os.remove(os.path.join(download_path, file))

print("Downloaded Files Deleted")

# ==================================================
# Close Browser
# ==================================================
time.sleep(3)
driver.quit()