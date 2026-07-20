#importing things
import requests
import smtplib
import schedule 
import time

#configuration
CITY = "Berlin"
SENDER_EMAIL = "hxssain08@gmail.com"
RECEIVER_EMAIl = "mmhussain113@gmail.com"
APP_PASSWORD = "ipsu jyxs woki ejnr"

#main function
def send_weather_report():
    print("sending weather report")

    #scraping weather data
    url = f"https://wttr.in/{CITY}?format=%t"
    temperature = requests.get(url).text.strip()
    
    #writing email structure
    subject = f"Daily weather alert: {CITY}"
    body = f"Good Morning, \n\nWe hope you're having a wonderful start to your day!\n\nHere's your weather update for today:\n\n📍 City: {CITY}\n🌡️ Current Temperature: {temperature}\n\nPlease plan your day accordingly and take any necessary precautions based on the weather conditions.\n\nWishing you a productive, safe, and pleasant day ahead!\n\nBest regards,\nWeather Notification Service"
    message = f"Subject: {subject}\n\n{body}"

    #sending email
    print("Connecting to the mail server...")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.sendmail(SENDER_EMAIL, RECEIVER_EMAIl, message.encode("utf-8"))
    server.quit()
    print("Email sent successfully!")

# Time scheduling
schedule.every(1).second.at("05:00").do(send_weather_report)
print("System is now fully automated and running in the background.")

while True:
    schedule.run_pending()
    time.sleep(1)