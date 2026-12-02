from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")
    driver.maximize_window()

    time.sleep(3)

    # Locate Google's top navigation header
    header = driver.find_element(By.CSS_SELECTOR, "header")

    # Capture only the header
    header.screenshot("header_screenshot.png")

    print("Header screenshot saved successfully")

finally:
    driver.quit()
