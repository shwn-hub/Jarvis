import customtkinter as ctk
import pyttsx3
import speech_recognition as sr
import threading
import datetime
import os
import webbrowser

# --- Voice Engine Setup ---
try:
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
except:
    pass

def speak_text(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        pass

def speak(text):
    update_status(f"Jarvis: {text}")
    threading.Thread(target=speak_text, args=(text,)).start()

# --- Voice Listening ---
def listen_command():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.dynamic_energy_threshold = True
    
    try:
        # Using Mic 1 explicitly
        with sr.Microphone(device_index=1) as source:
            update_status("Adjusting Mic...")
            r.adjust_for_ambient_noise(source, duration=1)
            
            update_status("LISTENING NOW...")
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            
            update_status("Processing...")
            query = r.recognize_google(audio, language='en-US')
            update_status(f"You: {query}")
            return query.lower()
            
    except sr.WaitTimeoutError:
        return "none"
    except sr.UnknownValueError:
        return "none"
    except Exception as e:
        print(f"Error: {e}")
        return "error"

# --- Logic ---
def on_listen_click():
    threading.Thread(target=process_voice).start()

def process_voice():
    query = listen_command()
    
    if query == "none":
        update_status("Didn't catch that.")
        return
    if query == "error":
        update_status("Mic Error.")
        return

    if 'hello' in query:
        speak("Greetings, Shawn.")
    elif 'time' in query:
        t = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"It is {t}")
    elif 'open google' in query:
        speak("Opening Google.")
        webbrowser.open("google.com")
    elif 'open youtube' in query:
        speak("Opening YouTube.")
        webbrowser.open("youtube.com")
    elif 'quit' in query:
        app.quit()
    else:
        speak("I heard you, but I don't know that command.")

# --- GUI ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("500x400")
app.title("J.A.R.V.I.S.")

title = ctk.CTkLabel(app, text="JARVIS SYSTEM", font=("Arial", 24, "bold"), text_color="#00E5FF")
title.pack(pady=30)
status_label = ctk.CTkLabel(app, text="Standby...", font=("Arial", 16))
status_label.pack(pady=30)

def update_status(text):
    status_label.configure(text=text)

btn = ctk.CTkButton(app, text="LISTEN", command=on_listen_click, height=60, width=200, fg_color="#00695C")
btn.pack(pady=50)

app.mainloop()
