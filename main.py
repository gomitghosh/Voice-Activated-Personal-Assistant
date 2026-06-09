import pyttsx3
import speech_recognition as sr
import requests
import threading
import time
from datetime import datetime
import webbrowser

# ==========================
# API KEYS
# ==========================

WEATHER_API_KEY = "f0abbb6a375a028993ff6ada1bc45360"
NEWS_API_KEY = "05d8528e11b44647a39e5c960a1e0d24"


# ==========================
# TEXT TO SPEECH
# ==========================

engine = pyttsx3.init()


def speak(text):
    print("\nAssistant:", text)
    engine.say(text)
    engine.runAndWait()

# ==========================
# VOICE INPUT
# ==========================


def listen():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
    except Exception as e:
        print("Voice Error:", e)
        return ""


# ==========================
# KEYBOARD / VOICE CHOICE
# ==========================


def get_command():
    print("\n==========================")
    print("1. Voice Input")
    print("2. Keyboard Input")
    print("==========================")
    choice = input("Choose input method: ").strip()
    if choice == "1":
        return listen()
    elif choice == "2":
        cmd = input("Enter command: ").strip().lower()
        return cmd
    else:
        print("Invalid choice!")
        return ""


# ==========================
# WEATHER
# ==========================


def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={WEATHER_API_KEY}"
        f"&units=metric")
    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code != 200:
            print(data)
            return "Unable to fetch weather."
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"]
        return (
            f"The temperature in {city} is "
            f"{temp} degree Celsius with {description}")
    except Exception as e:
        return f"Weather Error: {e}"


# ==========================
# NEWS
# ==========================


def get_news():
    url = (
        f"https://newsapi.org/v2/everything"
        f"?q=technology"
        f"&language=en"
        f"&sortBy=publishedAt"
        f"&pageSize=5"
        f"&apiKey={NEWS_API_KEY}")
    try:
        response = requests.get(url)
        data = response.json()
        if data.get("status") != "ok":
            print(data)
            return []
        headlines = []
        for article in data["articles"]:
            headlines.append(article["title"])
        return headlines
    except Exception as e:
        print("News Error:", e)
        return []


# ==========================
# REMINDER
# ==========================


def reminder(minutes, message):
    def task():
        time.sleep(minutes * 60)
        speak(message)
    threading.Thread(target=task).start()

# ==========================
# TIME
# ==========================


def current_time():
    return datetime.now().strftime("%I:%M %p")


# ==========================
# GOOGLE
# ==========================


def open_google():
    webbrowser.open("https://www.google.com")

# ==========================
# STARTUP
# ==========================


speak("Hello, I am your personal assistant.")


# ==========================
# MAIN LOOP
# ==========================


while True:
    command = get_command()
    print("DEBUG COMMAND =", command)
    if command == "":
        continue
    elif "weather" in command:
        city = input("Enter city: ")
        weather = get_weather(city)
        print(weather)
        speak(weather)
    elif "news" in command:
        headlines = get_news()
        if not headlines:
            speak("Unable to fetch news.")
        else:
            speak("Here are the latest headlines.")
            for headline in headlines:
                print(headline)
                speak(headline)
    elif "time" in command:
        current = current_time()
        print(current)
        speak(current)
    elif "open google" in command:
        open_google()
        speak("Opening Google")
    elif "reminder" in command:
        minutes = int(input("Minutes: "))
        message = input("Reminder Message: ")
        reminder(minutes, message)
        speak("Reminder set successfully")
    elif "exit" in command:
        speak("Goodbye")
        break
    else:
        print("Unknown command")
        speak("Unknown command")
