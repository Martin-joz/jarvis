-# voice.py
import pyttsx3
import speech_recognition as sr

# Initialize TTS engine
engine = pyttsx3.init()

def setup_voice():
    """Configure the voice settings."""
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    # Use voice index 0 (male) or 1 (female)
    engine.setProperty('voice', voices[0].id)

def speak(text: str):
    """Convert text to speech."""
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def listen() -> str:
    """Listen for a voice command and return text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            text = recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text.lower()
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            speak("Sorry, I couldn't connect to the speech service.")
            return ""

setup_voice()