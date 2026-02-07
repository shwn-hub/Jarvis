import speech_recognition as sr
r = sr.Recognizer()
print("Scanning mics...")
for i, n in enumerate(sr.Microphone.list_microphone_names()): print(f"{i}: {n}")
with sr.Microphone() as s:    print("SPEAK NOW!")
    try:
        a = r.listen(s, timeout=5)
        print("Heard:", r.recognize_google(a))
    except Exception as e:
        print("Error:", e)
