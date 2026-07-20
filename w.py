import smtplib
sender_email = "hxssain08@gmail.com"
receiver_email = "shakil.dreamers@gmail.com"
app_password = "ipsu jyxs woki ejnr"

subject = "my first python email code"
body = "Hello, i am a python email bot.hope you like it.Thanks for usimg it and have a nice day"

message = f"Subject: {subject} \n\n {body}"

try:
    print("connecting to the mail server...")
    server = smtplib.SMTP("smtp.gmail.com" ,587)
    server.starttls()

    print("logging gmail with the secret code...")
    server.login(sender_email, app_password)

    print("sending the email")
    server.sendmail(sender_email, receiver_email, message)
    print("email sent succesflly")

except Exception as e:
    print(f"Error: {e}")

finally:
    server.quit