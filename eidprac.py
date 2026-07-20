#importing necessary tings
import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
#selecting chrome as browser
driver = webdriver.Chrome()
#selecting website
driver.get("https://www.startech.com.bd/monitor")
#creating file
file = open("monitor.csv", mode="w", encoding="utf-8")
writer = csv.writer(file)
writer.writerow(["Monitor Name", "Price"])
page_number = 22
#running loop
while True:
    print(f"\nScraping page {page_number}...")
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "p-item")))
    monitors = driver.find_elements(By.CLASS_NAME, "p-item")
#showing monitor price and title
    for monitor in monitors:
        monitor_title = monitor.find_element(By.CLASS_NAME, "p-item-name").text
        monitor_price = monitor.find_element(By.CLASS_NAME, "p-item-price").text

        # print(f"Saving {monitor_title} with price {monitor_price}...")
        writer.writerow([monitor_title, monitor_price])
    #getting to the next page
    try:
        next_button = driver.find_element(By.XPATH, "//a[contains(text(), 'NEXT')]")
        driver.execute_script("arguments[0].click();", next_button)
        time.sleep(3)
        page_number = page_number + 1
        #end of file
    except:
        print("No more pages to scrape.")
        break
#closing the code
file.close()
driver.quit()
print("Scraping completed. Data saved to monitor.csv file.")