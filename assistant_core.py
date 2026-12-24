import subprocess
import speech_recognition as sr
import win32com.client
import datetime
import webbrowser
import wikipedia

# Voice engine
speaker = win32com.client.Dispatch("SAPI.SpVoice")
voices = speaker.GetVoices()
speaker.Voice = voices.Item(1)
speaker.Rate = 0
speaker.Volume = 100


def speak(text):
    print("Mini Alexa:", text)
    speaker.Speak(text)


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source, timeout=5, phrase_time_limit=8
            )
            command = recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except sr.WaitTimeoutError:
            return ""

        except sr.UnknownValueError:
            return "not understood"

        except sr.RequestError:
            return "internet error"



def process_command(command):

    if "hello" in command or "hi" in command:
        response = "Hello! How can I help you?"

    elif "open notepad" in command:
        subprocess.Popen(["notepad"])
        response = "Opening Notepad"

    elif "open calculator" in command:
        subprocess.Popen(["calc"])
        response = "Opening Calculator"

    elif "search google for" in command:
        query = command.replace("search google for", "").strip()

        if query:
            response = "Searching Google for " + query
            webbrowser.open(
                "https://www.google.com/search?q=" + query.replace(" ", "+")
            )
        else:
            response = "Please tell me what to search for."

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = "The current time is " + current_time

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        response = "Today's date is " + today

    elif "who are you" in command:
        response = "I am Mini Alexa, your virtual AI assistant."

    elif "open youtube" in command:
        response = "Opening YouTube"
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        response = "Opening Google"
        webbrowser.open("https://www.google.com")

    elif "wikipedia about" in command:
        topic = command.replace("wikipedia about", "").strip()

        if topic:
            try:
                response = wikipedia.summary(topic, sentences=2)
            except Exception:
                response = "Sorry, I could not find that information."
        else:
            response = "Please tell me a topic."

    elif command == "not understood":
        response = "Sorry, I could not understand."

    elif command == "internet error":
        response = "Please check your internet connection."

    else:
        response = "Sorry, I cannot perform that command yet."

    speak(response)
    return response



