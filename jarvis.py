import pyttsx3
import speech_recognition as sr
import datetime
import time
import os  # ✅ Added for opening apps like Notepad
import wikipedia
# Define the speak function
def speak(audio):
    engine = pyttsx3.init('sapi5')  # Re-initialize each time to avoid bugs
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(audio)
    print(audio)
    engine.runAndWait()

# Define the takecommand function
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=1, phrase_time_limit=5)
            query = r.recognize_google(audio, language='en-US')
            print(f"User said: {query}")
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
            return ""
        except sr.RequestError:
            print("Could not request results from Google Speech Recognition service.")
            return ""
    return query

# Define the wish function
def wish():
    hour = datetime.datetime.now().hour

    if 5 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    elif 18 <= hour < 21:
        speak("Good Evening!")
    else:
        speak("Good Night!")

    speak("I am Jarvis sir, please tell me how can I help you")

# Run this only if this file is executed directly
if __name__ == "__main__":
    wish()

    query = takecommand().lower()  # ✅ Get user's command in lowercase

    # ✅ Logic to open Notepad
    if 'open notepad' in query:
        npath = "C:\\Windows\\System32\\notepad.exe"
        os.startfile(npath) 
    
    elif "open cmd" in query:
        os.system("start cmd")

    elif "wikipedia" in query:
        speak("naveen sir i am your robot searching wikipedia just a second")
        query = query.replace("wikipedia","")
        results = wikipedia.summary(query,sentences=3)
        speak("naveen sir i find it")
        speak(results)
        print(results)