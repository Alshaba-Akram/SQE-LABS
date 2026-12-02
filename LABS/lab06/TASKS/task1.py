from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    websites = {
        "google": "https://www.google.com",
        "wikipedia": "https://www.wikipedia.org",
        "youtube": "https://www.youtube.com"
    }

    driver.maximize_window()

    for name, url in websites.items():
        driver.get(url)
        time.sleep(3)

        filename = name + "_screenshot.png"
        driver.save_screenshot(filename)

        print(filename, "saved successfully")

finally:
    driver.quit()
