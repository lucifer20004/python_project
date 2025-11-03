import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import webbrowser
import wikipedia
import pywhatkit
import random
import threading

# ------------------- SPEECH ENGINE SETUP -------------------
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ------------------- RECOGNITION -------------------
def take_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        chat_log.insert(tk.END, "Bot: Listening...\n")
        chat_log.yview(tk.END)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            query = recognizer.recognize_google(audio, language='en-in')
            chat_log.insert(tk.END, f"You (voice): {query}\n")
            chat_log.yview(tk.END)
            process_command(query.lower())
        except sr.UnknownValueError:
            chat_log.insert(tk.END, "Bot: Sorry, I didn't catch that.\n")
            chat_log.yview(tk.END)
            speak("Sorry, I didn't catch that.")
        except sr.RequestError:
            chat_log.insert(tk.END, "Bot: Speech service is down.\n")
            chat_log.yview(tk.END)
            speak("Speech service is down.")

# ------------------- COMMAND PROCESSING -------------------
def process_command(command):
    if 'search' in command:
        query = command.replace('search', '').strip()
        if query:
            speak(f"Searching {query}")
            chat_log.insert(tk.END, f"Bot: Searching for {query}\n")
            webbrowser.open(f"https://www.google.com/search?q={query}")
        else:
            chat_log.insert(tk.END, "Bot: What do you want me to search for?\n")

    elif 'wikipedia' in command:
        query = command.replace('wikipedia', '').strip()
        speak("Searching Wikipedia...")
        try:
            result = wikipedia.summary(query, sentences=2)
            chat_log.insert(tk.END, f"Bot (Wikipedia): {result}\n")
            speak(result)
        except Exception:
            chat_log.insert(tk.END, "Bot: Could not find that on Wikipedia.\n")
            speak("Could not find that on Wikipedia.")

    elif 'play' in command or 'youtube' in command:
        query = command.replace('play', '').replace('youtube', '').strip()
        speak(f"Playing {query} on YouTube.")
        chat_log.insert(tk.END, f"Bot: Playing {query} on YouTube.\n")
        pywhatkit.playonyt(query)

    elif 'exit' in command or 'quit' in command or 'close' in command:
        speak("Goodbye, shutting down.")
        root.destroy()

    else:
        chat_log.insert(tk.END, "Bot: I can search, play videos, or fetch info from Wikipedia.\n")
        speak("I can search, play videos, or fetch info from Wikipedia.")

# ------------------- TEXT COMMAND -------------------
def send_text_command():
    command = entry_box.get()
    entry_box.delete(0, tk.END)
    if command:
        chat_log.insert(tk.END, f"You: {command}\n")
        chat_log.yview(tk.END)
        threading.Thread(target=process_command, args=(command.lower(),)).start()

# ------------------- GREETING -------------------
def greet_user():
    greetings = [
        "Hey there! Ready to roll?",
        "Hi! What are we doing today?",
        "Yo! You look like someone with questions.",
        "Hello, human. How can I serve your noble browsing habits?",
        "Greetings! I’m all ears — or circuits, close enough."
    ]
    greeting = random.choice(greetings)
    chat_log.insert(tk.END, f"Bot: {greeting}\n\n")
    speak(greeting)

# ------------------- GUI SETUP -------------------
root = tk.Tk()
root.title("Chatbot (Voice + Text)")
root.geometry("600x400")

chat_log = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 11))
chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

entry_box = tk.Entry(entry_frame, font=("Arial", 12), width=45)
entry_box.grid(row=0, column=0, padx=5)

send_button = tk.Button(entry_frame, text="Send", font=("Arial", 10, "bold"),
                        bg="#4CAF50", fg="white", width=10, command=send_text_command)
send_button.grid(row=0, column=1, padx=5)

listen_button = tk.Button(entry_frame, text="🎤 Listen", font=("Arial", 10, "bold"),
                          bg="#2196F3", fg="white", width=10, command=lambda: threading.Thread(target=take_voice_input).start())
listen_button.grid(row=0, column=2, padx=5)

# ------------------- STARTUP -------------------
greet_user()

root.mainloop()
