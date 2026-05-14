import tkinter as tk
import requests

# Replace with your own API key
API_KEY = "YOUR_API_KEY"

# Location: Victoria Falls, Zimbabwe
CITY = "Victoria Falls"
COUNTRY = "ZW"

# API URL
url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY},{COUNTRY}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        # Extract data
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        print(f"Weather in {CITY}, Zimbabwe:")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description}")

    else:
        print("Error fetching weather data:", data.get("message", "Unknown error"))

except Exception as e:
    print("Something went wrong:", e)