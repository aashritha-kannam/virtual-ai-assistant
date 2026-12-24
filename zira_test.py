
import win32com.client

# Connect directly to Windows speech
speaker = win32com.client.Dispatch("SAPI.SpVoice")

# Select Microsoft Zira
voices = speaker.GetVoices()
speaker.Voice = voices.Item(1)

# Set speaking speed and volume
speaker.Rate = 0
speaker.Volume = 100

print("Testing Microsoft Zira voice...")

speaker.Speak("Good evening!")
speaker.Speak("The current time is nine forty six PM.")
speaker.Speak("Hello! I am your Mini Alexa assistant.")

print("Voice test completed!")
