#1.do any task after a certain period

#print("task completed after 5 seconds")

#do any task after 5 seconds
#import time
#print("starting a repeated task...")

#while True:
   # print("this message will be printed every 5 seconds")
   # time.sleep(5)

#do any task a certain time everyday
#import schedule
#import time

#def afternoon_greeting():
    #print("good afternoon. it's time to wake up")

#schedule.every().day.at("17:32").do(afternoon_greeting)
#while True:
    #schedule.run_pending()
    #time.sleep(1)

#get tempreature every 1 hour (schedule+basic web scraping)
import requests
from bs4 import BeautifulSoup
import schedule
import time
def get_temperature():
    url = "https://wttr.in/Bariloche?format=%t"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            print(f"update:current temperature in bariloche is {response.text}")
        else:
            print("could no fetch temperature right now")

    except Exception as e:
        print(f"error: {e}")

schedule.every(1).hour.do(get_temperature)

print("weather bot is active.fetching temperature every 1 hour")
get_temperature()

while True:
    
 
