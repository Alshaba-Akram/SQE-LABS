from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

# ChromeDriver Setup
service = Service(
    r"C:\Users\alsha\.cache\selenium\chromedriver\win64\158.0.8127.36\chromedriver.exe"
)

driver = webdriver.Chrome(service=service)

# Open Website
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

# Enter Name
name = "Alshaba"

# Click Prompt Button
driver.find_element(By.ID, "promtButton").click()

# Switch to Alert
alert = driver.switch_to.alert

# Print Prompt Message
print("Prompt Message:", alert.text)

# Enter Name and Accept
alert.send_keys(name)
alert.accept()

time.sleep(2)

# Get Result
result = driver.find_element(By.ID, "promptResult").text

print("Result:", result)

# Verify Name
if name in result:
    print("Verification Successful")
else:
    print("Verification Failed")

# Close Browser
driver.quit()
