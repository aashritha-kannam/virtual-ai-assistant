

import pyttsx3

engine = pyttsx3.init('sapi5')

engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

print("Mini Alexa voice testing...")

# Add all sentences to the speech queue
engine.say("Good evening!")
engine.say("The current time is nine forty six PM.")
engine.say("How can I help you today?")

# Speak all sentences together
engine.runAndWait()

print("Voice test completed!")

