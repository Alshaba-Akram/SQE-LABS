from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

text_inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)

print("Number of text inputs:", len(text_inputs))

for element in text_inputs:
    print("ID:", element.get_attribute("id"))
    print("Name:", element.get_attribute("name"))
driver.quit()

