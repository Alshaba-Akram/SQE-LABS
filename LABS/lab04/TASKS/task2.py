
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

# Click Confirmation Button
driver.find_element(By.ID, "confirmButton").click()

# Switch to Alert
alert = driver.switch_to.alert

# Print Alert Message
print("Alert Message:", alert.text)

# Click Cancel
alert.dismiss()

time.sleep(2)

# Verify Result
result = driver.find_element(By.ID, "confirmResult").text

print("Result:", result)

# Close Browser
driver.quit()
