# skills.py
import os
import subprocess
import webbrowser
import pyautogui
import psutil

# Map of common app names to their executable or path
APP_MAP = {
    "chrome":       "chrome",
    "firefox":      "firefox",
    "notepad":      "notepad",
    "calculator":   "calc",
    "spotify":      "spotify",
    "vscode":       "code",
    "explorer":     "explorer",
    "task manager": "taskmgr",
    "paint":        "mspaint",
}

def open_app(app_name: str) -> str:
    """Open an application by name."""
    app_name = app_name.lower()
    if app_name in APP_MAP:
        try:
            subprocess.Popen(APP_MAP[app_name])
            return f"Opening {app_name}!"
        except FileNotFoundError:
            return f"Couldn't find {app_name} on your PC."
    else:
        # Try running it directly as a command
        try:
            subprocess.Popen(app_name)
            return f"Trying to open {app_name}..."
        except:
            return f"I don't know how to open {app_name} yet."

def search_web(query: str) -> str:
    """Open a web search in the default browser."""
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(url)
    return f"Searching for {query}!"

def take_screenshot() -> str:
    """Take a screenshot and save it."""
    screenshot = pyautogui.screenshot()
    path = os.path.expanduser("~/Desktop/jarvis_screenshot.png")
    screenshot.save(path)
    return "Screenshot saved to your Desktop!"

def get_system_info() -> str:
    """Get basic system info."""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    return f"CPU is at {cpu}% and RAM usage is {ram.percent}%."

def type_text(text: str) -> str:
    """Type text at the current cursor position."""
    import time
    time.sleep(1)
    pyautogui.typewrite(text, interval=0.05)
    return f"Typed: {text}"s
