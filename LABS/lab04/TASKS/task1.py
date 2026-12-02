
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

# 1. Simple Alert
driver.find_element(By.ID, "alertButton").click()

alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

time.sleep(2)

# 2. Confirmation Alert
driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Alert:", alert.text)
alert.accept()

time.sleep(2)

# 3. Prompt Alert
driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Prompt Alert:", alert.text)
alert.send_keys("Alshaba")
alert.accept()

time.sleep(2)

# Close Browser
driver.quit()
