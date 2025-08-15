#!/Users/vidit/Desktop/Alfred/.venv/bin/python3
import speech_recognition as sr
import webbrowser
import asyncio
import edge_tts
import os
import datetime
import requests

recognizer = sr.Recognizer()

# Async edge-tts speak
async def speak_edge(text):
    communicate = edge_tts.Communicate(text=text, voice="en-GB-RyanNeural")
    await communicate.save("temp_audio.mp3")
    os.system("afplay temp_audio.mp3")  # macOS uses afplay

def speak(text):
    print(f"Alfred: {text}")
    asyncio.run(speak_edge(text))

def take_command():
    try:
        with sr.Microphone() as source:
            print(" Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
    except sr.WaitTimeoutError:
        print(" Timeout: No speech detected.")
    except sr.UnknownValueError:
        print(" Could not understand audio.")
    except sr.RequestError as e:
        print(f" API Error: {e}")

    # Voice failed — ask for input
    typed_command = input("Couldn't hear you. Please type your command: ")
    return typed_command.lower()

def get_location():
    try:
        response = requests.get("https://ipapi.co/json/")
        data = response.json()
        city = data.get("city", "Unknown City")
        region = data.get("region", "Unknown Region")
        country = data.get("country_name", "Unknown Country")
        loc = data.get("loc", "0,0")  # latitude,longitude
        return f"You are in {city}, {region}, {country} at coordinates {loc}."
    except:
        return "Unable to fetch your location."

# Get current time
def get_current_time():
    now = datetime.datetime.now()
    return f"The current time is {now.strftime('%I:%M %p')}"

if __name__ == "__main__":
    speak("Initializing Alfred...")

    while True:
        command = take_command()

        if command == "":
            continue

        elif "alfred" in command:
            speak("Yes?")
            continue

        elif "stop" in command or "exit" in command:
            speak("Goodbye Vidit.")
            break

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
        
        elif "open linkdin" in command:
            speak("Opening LinkedIn")
            webbrowser.open("https://www.linkedin.com")

        elif "open instagram" in command:
            speak("Opening Instagram")
            webbrowser.open("https://www.instagram.com")

        elif "open mail" in command:
            speak("Opening Mail")
            webbrowser.open("https://mail.google.com")

        elif "time" in command or "current time" in command or "what time" in command:
            current_time = get_current_time()
            speak(current_time)

        elif "location" in command or "where am i" in command:
            location_info = get_location()
            speak(location_info)

        else:
            speak(f"You said: {command}")