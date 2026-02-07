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
import random
import time

print("--- JARVIS ULTIMATE STARTING ---")

# --- GLOBAL FLAGS ---
is_listening = False
is_speaking = False
wake_word_mode = False

# --- ENGINE ---
engine = pyttsx3.init()
def speak(text):
    global is_speaking
    is_speaking = True
    print(f"JARVIS: {text}")
    try:
        status_label.configure(text=f"Jarvis: {text}")
        engine.say(text)
        engine.runAndWait()
    except:
        pass
    is_speaking = False
    status_label.configure(text="Standby")

# --- LISTENER ---
def listen_once(timeout=5):
    global is_listening
    r = sr.Recognizer()
    mic_idx = 1
    
    with sr.Microphone(device_index=mic_idx) as source:
        is_listening = True
        status_label.configure(text="Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=5)
            is_listening = False
            status_label.configure(text="Thinking...")
            text = r.recognize_google(audio).lower()
            print(f"Heard: {text}")
            return text
        except:
            is_listening = False
            return ""

def wake_word_loop():
    global wake_word_mode
    while True:
        if wake_word_mode:
            text = listen_once(timeout=2)
            if "jarvis" in text:
                speak("Yes sir?")
                cmd = listen_once(timeout=5)
                if cmd:
                    process_command(cmd)
        time.sleep(0.5)

def on_listen_click():
    threading.Thread(target=lambda: process_command(listen_once())).start()

# --- COMMANDS ---
def process_command(cmd):
    status_label.configure(text=f"You: {cmd}")
    if not cmd: return

    # HARDWARE
    if "volume up" in cmd:
        pyautogui.press("volumeup", presses=5)
        speak("Volume up.")
    elif "volume down" in cmd:
        pyautogui.press("volumedown", presses=5)
        speak("Volume down.")
    elif "mute" in cmd:
        pyautogui.press("volumemute")
        speak("Muted.")
    elif "brightness" in cmd:
        try:
            if "up" in cmd: sbc.set_brightness('+10')
            elif "down" in cmd: sbc.set_brightness('-10')
            speak("Brightness adjusted.")
        except: speak("Brightness error.")

    # KNOWLEDGE
    elif "who is" in cmd or "what is" in cmd:
        speak("Searching...")
        topic = cmd.replace("who is", "").replace("what is", "").strip()
        try:
            res = wikipedia.summary(topic, sentences=1)
            speak(res)
        except: speak("Not found.")

    # WEB
    elif "open" in cmd:
        if "spotify" in cmd: webbrowser.open("open.spotify.com")
        elif "google" in cmd: webbrowser.open("google.com")
        elif "youtube" in cmd: webbrowser.open("youtube.com")
        elif "crazy games" in cmd: webbrowser.open("crazygames.com")
        speak("Opening.")
        
    elif "hello" in cmd: speak("Hello Shawn.")
    elif "time" in cmd: speak(datetime.datetime.now().strftime("%I:%M %p"))
    elif "quit" in cmd: app.quit()
    elif "lock" in cmd: os.system("rundll32.exe user32.dll,LockWorkStation")
    else: speak("I heard you.")

# --- VISUALIZER ---
def animate_visualizer():
    bars = [bar1, bar2, bar3, bar4, bar5]
    while True:
        if is_speaking or is_listening:
            for bar in bars:
                val = random.uniform(0.1, 1.0)
                bar.set(val)
            time.sleep(0.05)
        else:
            for bar in bars:
                bar.set(0.0) # Flat
            time.sleep(0.2)

def toggle_wake_mode():
    global wake_word_mode
    wake_word_mode = switch_var.get()
    if wake_word_mode:
        status_label.configure(text="Wake Mode: Say 'Jarvis'")
    else:
        status_label.configure(text="Wake Mode: OFF")

# --- GUI ---
ctk.set_appearance_mode("Dark")
app = ctk.CTk()
app.geometry("500x500")
app.title("JARVIS ULTIMATE")

ctk.CTkLabel(app, text="JARVIS SYSTEM", font=("Orbitron", 24, "bold"), text_color="#00E5FF").pack(pady=20)

vis_frame = ctk.CTkFrame(app, fg_color="transparent")
vis_frame.pack(pady=20)
bar1 = ctk.CTkProgressBar(vis_frame, orientation="vertical", width=20, height=100)
bar2 = ctk.CTkProgressBar(vis_frame, orientation="vertical", width=20, height=100)
bar3 = ctk.CTkProgressBar(vis_frame, orientation="vertical", width=20, height=100)
bar4 = ctk.CTkProgressBar(vis_frame, orientation="vertical", width=20, height=100)
bar5 = ctk.CTkProgressBar(vis_frame, orientation="vertical", width=20, height=100)
bar1.pack(side="left", padx=5); bar2.pack(side="left", padx=5); bar3.pack(side="left", padx=5); bar4.pack(side="left", padx=5); bar5.pack(side="left", padx=5)

status_label = ctk.CTkLabel(app, text="Standby", font=("Arial", 18))
status_label.pack(pady=20)

ctk.CTkButton(app, text="??? TAP TO SPEAK", command=on_listen_click, height=50, width=200, fg_color="#00695C").pack(pady=10)

switch_var = ctk.BooleanVar(value=False)
switch = ctk.CTkSwitch(app, text="Enable 'Hey Jarvis'", command=toggle_wake_mode, variable=switch_var)
switch.pack(pady=20)

threading.Thread(target=animate_visualizer, daemon=True).start()
threading.Thread(target=wake_word_loop, daemon=True).start()

app.mainloop()
