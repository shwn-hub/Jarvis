import customtkinter as ctk
import pyttsx3
import speech_recognition as sr
import threading
import datetime
import webbrowser
import os
import wikipedia
import screen_brightness_control as sbc
import pyautogui

print("--- JARVIS STARTING ---")

# --- ENGINE ---
engine = pyttsx3.init()
def speak(text):
    print(f"JARVIS: {text}")
    try:
        threading.Thread(target=lambda: engine.say(text) or engine.runAndWait()).start()
        status_label.configure(text=f"Jarvis: {text}")
    except:
        pass

# --- LISTENER ---
def listen_thread():
    r = sr.Recognizer()
    mic_idx = 1
    
    with sr.Microphone(device_index=mic_idx) as source:
        status_label.configure(text="Adjusting Noise...")
        r.adjust_for_ambient_noise(source)
        status_label.configure(text="LISTENING! Speak now.")
        print("Listening...")
        
        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=6)
            status_label.configure(text="Thinking...")
            text = r.recognize_google(audio).lower()
            status_label.configure(text=f"You said: {text}")
            print(f"You said: {text}")
            process_command(text)
        except Exception as e:
            status_label.configure(text="Error / Timeout")
            print(f"Error: {e}")
def start_listening():
    threading.Thread(target=listen_thread).start()

# --- COMMANDS ---
def process_command(cmd):
    # --- HARDWARE ---
    if "volume up" in cmd:
        pyautogui.press("volumeup", presses=5)
        speak("Volume increasing.")
    elif "volume down" in cmd:
        pyautogui.press("volumedown", presses=5)
        speak("Volume decreasing.")
    elif "mute" in cmd:
        pyautogui.press("volumemute")
        speak("Muted.")
        
    elif "brightness" in cmd:
        try:
            if "up" in cmd:
                sbc.set_brightness('+10')
                speak("Brightness up.")
            elif "down" in cmd:
                sbc.set_brightness('-10')
                speak("Brightness down.")
            elif "set" in cmd or "to" in cmd:
                import re
                num = int(re.search(r'\d+', cmd).group())
                sbc.set_brightness(num)
                speak(f"Brightness set to {num} percent.")
        except:
            speak("Brightness error.")

    # --- WIKIPEDIA ---
    elif "who is" in cmd or "who was" in cmd or "what is" in cmd or "tell me about" in cmd:
        if "time" in cmd:
            speak(datetime.datetime.now().strftime("%I:%M %p"))
            return
        speak("Checking Wikipedia...")
        topic = cmd.replace("who is", "").replace("who was", "")
        topic = topic.replace("what is", "").replace("tell me about", "")
        topic = topic.replace("wikipedia", "").strip()
        try:
            results = wikipedia.summary(topic, sentences=2)
            speak("Found this:")
            speak(results)
        except:
            speak("I couldn't find anything.")

    elif "hello" in cmd:
        speak("Hello Shawn.")
    elif "time" in cmd:
        speak(datetime.datetime.now().strftime("%I:%M %p"))
    elif "calculate" in cmd:
        try:
            math_str = cmd.replace("calculate", "").replace("x", "*").replace("times", "*")
            res = eval(math_str)
            speak(f"Answer is {res}")
        except:
            speak("Math error.")
    # --- POWER ---
    elif "shutdown" in cmd:
        speak("Shutting down in 60 seconds.")
        os.system("shutdown /s /t 60")
    elif "restart" in cmd:
        speak("Restarting in 60 seconds.")
        os.system("shutdown /r /t 60")
    elif "cancel" in cmd or "abort" in cmd:
        speak("Aborted.")
        os.system("shutdown /a")
    elif "lock" in cmd:
        os.system("rundll32.exe user32.dll,LockWorkStation")

    # --- WEB ---
    elif "spotify" in cmd or "music" in cmd:
        webbrowser.open("open.spotify.com")
        speak("Opening Spotify.")
    elif "crazy games" in cmd:
        webbrowser.open("crazygames.com")
        speak("Opening Crazy Games.")
    elif "google" in cmd and "open" in cmd:
        webbrowser.open("google.com")
        speak("Opening Google.")
    elif "youtube" in cmd and "open" in cmd:
        webbrowser.open("youtube.com")
        speak("Opening YouTube.")
    elif "war thunder" in cmd and "open" in cmd:
        webbrowser.open("warthunder.com")
        speak("Opening War Thunder.")
        
    elif "quit" in cmd:
        app.quit()
    else:
        speak("I heard you.")

# --- GUI ---
ctk.set_appearance_mode("Dark")
app = ctk.CTk()
app.geometry("400x400")
app.title("JARVIS ASYNC")
status_label = ctk.CTkLabel(app, text="Press Button", font=("Arial", 20), wraplength=350)
status_label.pack(pady=50)
btn = ctk.CTkButton(app, text="LISTEN", command=start_listening, height=50)
btn.pack(pady=20)
app.mainloop()
