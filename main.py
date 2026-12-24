
import speech_recognition as sr
import win32com.client
import datetime
import webbrowser
import wikipedia

# Initialize Windows voice engine
speaker = win32com.client.Dispatch("SAPI.SpVoice")

# Select Microsoft Zira
voices = speaker.GetVoices()
speaker.Voice = voices.Item(1)

speaker.Rate = 0
speaker.Volume = 100


# Speak function
def speak(text):
    print("Mini Alexa:", text)
    speaker.Speak(text)


# Listen function
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(
                source, timeout=5, phrase_time_limit=8
            )

            print("Recognizing...")

            command = recognizer.recognize_google(audio)
            print("You:", command)

            return command.lower()

        except sr.WaitTimeoutError:
            return ""

        except sr.UnknownValueError:
            speak("Sorry, I could not understand.")
            return ""

        except sr.RequestError:
            speak("Please check your internet connection.")
            return ""


# Greeting function
def wish_me():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("Hello! I am Mini Alexa. How can I help you?")


# Main assistant
def run_assistant():

    wish_me()

    while True:

        command = listen()

        if not command:
            continue

        if "hello" in command or "hi" in command:
            speak("Hello! How can I help you?")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "who are you" in command:
            speak("I am Mini Alexa, your virtual AI assistant.")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "wikipedia about" in command:
            topic = command.replace("wikipedia about", "").strip()

            if topic:
                try:
                    result = wikipedia.summary(topic, sentences=2)
                    speak(result)
                except Exception:
                    speak("Sorry, I could not find that information.")
            else:
                speak("Please tell me a topic.")

        elif "stop" in command or "exit" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("Sorry, I cannot perform that command yet.")


# Start assistant
if __name__ == "__main__":
    run_assistant()
