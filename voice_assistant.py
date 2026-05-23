import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        query = r.recognize_google(audio)
        print(query)
        return query.lower()

    except:
        return "none"

speak("Hello, I am your voice assistant")

while True:
    query = take_command()

    if 'youtube' in query:
        webbrowser.open("https://youtube.com")
    elif 'google' in query:
        webbrowser.open("https://google.com")

    elif 'time' in query:
        time = datetime.datetime.now().strftime('%H:%M:%S')
        speak(time)

    elif 'exit' in query:
        speak("Goodbye")
        break