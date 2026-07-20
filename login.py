from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print ("Starting the typing robot...")
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(2)

#find the username field
username_field = driver.find_element(By.ID, "username")
username_field.send_keys("student")
print("username field found and entered")
time.sleep(2)

#find the password field
password_field = driver.find_element(By.ID, "password")
password_field.send_keys("1234")
print("password field found and entered")
time.sleep(2)

#find and click the login button
driver.find_element(By.ID, "submit").click()
print("login button clicked")
time.sleep(5)
driver.quit()
print("quitting the browser")