# main.py
from voice import speak, listen
from brain import think
from skills import open_app, search_web, take_screenshot, get_system_info

def handle_command(command: dict):
    action = command.get("action", "say")

    if action == "say":
        speak(command.get("message", "I'm not sure what to do."))

    elif action == "open_app":
        result = open_app(command.get("app", ""))
        speak(result)

    elif action == "search_web":
        result = search_web(command.get("query", ""))
        speak(result)

    elif action == "screenshot":
        result = take_screenshot()
        speak(result)

    elif action == "system_info":
        result = get_system_info()
        speak(result)

    else:
        speak("I received an unknown command.")

def run():
    speak("JARVIS online. How can I help you?")
    print("\n--- JARVIS is running. Say something! (Ctrl+C to stop) ---\n")

    while True:
        try:
            user_input = listen()

            if not user_input:
                continue

            if any(word in user_input for word in ["goodbye", "shut down", "exit", "bye"]):
                speak("Shutting down. Goodbye!")
                break

            command = think(user_input)
            handle_command(command)

        except KeyboardInterrupt:
            speak("JARVIS shutting down.")
            break

if __name__ == "__main__":
    run()