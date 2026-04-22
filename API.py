# Selenium Python - API Testing using Requests
# Install:
# pip install requests

import requests
import json

# ==================================================
# BASE URL
# ==================================================
base_url = "https://jsonplaceholder.typicode.com"

# ==================================================
# 1. GET Request
# ==================================================
headers = {
    "User-Agent": "Python Requests",
    "Accept": "application/json"
}

response = requests.get(f"{base_url}/users/2", headers=headers)

print("GET Status Code:", response.status_code)
print("GET Response:", response.json())

# ==================================================
# 2. POST Request
# ==================================================
payload = {
    "name": "Ratika",
    "email": "ratika@example.com"
}

response = requests.post(f"{base_url}/posts", json=payload)

print("POST Status Code:", response.status_code)
print("POST Response:", response.json())

# ==================================================
# 3. PUT Request
# ==================================================
update_payload = {
    "name": "Ratika Updated",
    "email": "ratika.updated@example.com"
}

response = requests.put(f"{base_url}/users/2", json=update_payload)

print("PUT Status Code:", response.status_code)
print("PUT Response:", response.json())

# ==================================================
# 4. PATCH Request
# ==================================================
patch_payload = {
    "email": "ratika.patch@example.com"
}

response = requests.patch(f"{base_url}/users/2", json=patch_payload)

print("PATCH Status Code:", response.status_code)
print("PATCH Response:", response.json())

# ==================================================
# 5. DELETE Request
# ==================================================
response = requests.delete(f"{base_url}/users/2")

print("DELETE Status Code:", response.status_code)

# ==================================================
# 6. Headers Validation
# ==================================================
print("Content Type:", response.headers.get("Content-Type"))

# ==================================================
# 7. JSON Field Validation
# ==================================================
response = requests.get(f"{base_url}/users/3")

data = response.json()

print("User Name:", data["name"])
print("User Email:", data["email"])

# ==================================================
# 8. Assertion Example
# ==================================================
assert response.status_code == 200
assert data["id"] == 2

print("Assertions Passed")

# ==================================================
# 9. Pretty Print JSON
# ==================================================
print(json.dumps(data, indent=4))

# ==================================================
# 10. Save Response Data to JSON File
# ==================================================
data = response.json()

# Update the name field in the data
data["name"] = "Automation Tester"

with open("user_data.json", "w") as json_file:
    json.dump(data, json_file, indent=4)

print("Response data saved to user_data.json with updated name")
