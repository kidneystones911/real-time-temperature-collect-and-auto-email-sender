# What is API?
# API stands for Application Programming Interface. It is a set of rules and protocols that allows different software applications to communicate with each other. An API defines how requests and responses should be structured, enabling developers to interact with a service or application without needing to understand its internal workings. APIs are commonly used to enable integration between different systems, allowing them to share data and functionality seamlessly.
# API Key.
# An API key is a unique identifier that is used to authenticate and authorize requests to an API. It is typically included in the request headers or as a query parameter. API keys are used to verify the identity of the requester and ensure that the request is authorized.
# JSON
# JSON (JavaScript Object Notation) is a lightweight data interchange format that is easy for humans to read and write and easy for machines to parse and generate. It is commonly used in APIs to structure data in a way that can be easily transmitted over the internet.


# Key value pair
# Array

#get city weather data with api key
import requests
API_KEY = "b02e290cdfc65ddbee409728737a1255"

city = "Dhaka"

API = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
print(f"Ask the weather satelite about {city}... ")

#fetch requests
response = requests.get(api)
weather_data = response.json()

if response.status_code == 200:
    temp = weather_data["main"]["temp"]
    humidity = weather_data["main"]["humidity"]


    print("\n......LIVE WEATHER REPORT......")
    print(f"City: {city}")
    print(f"Temperature: {temp - 273.15:.2f}°C")
    print(f"Humidity: {humidity}%")
    print("Have a great day.")

elif response.status_code == 401:
    print("Invalid api key. Please check your api key again.")

else:
    print("Something went wrong.Please try again later.")




