import speech_recognition as sr
try:
    print("\n--- MIC TESTER ---")
    mic_list = sr.Microphone.list_microphone_names()
    for i, name in enumerate(mic_list):
        print(f"{i}: {name}")
    
    idx = int(input("\nEnter Mic ID to test: "))
    
    r = sr.Recognizer()
    with sr.Microphone(device_index=idx) as source:
        print(f"\nListening on Mic {idx}...")
        r.adjust_for_ambient_noise(source)
        print(">>> SAY SOMETHING! <<<")
        audio = r.listen(source, timeout=5)
        print("Got audio. Translating...")
        print("YOU SAID: " + r.recognize_google(audio))
except Exception as e:
    print(f"Error: {e}")
