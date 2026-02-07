import speech_recognition as sr

def test_mic(index):
    r = sr.Recognizer()
    try:        with sr.Microphone(device_index=index) as source:
            print(f"\nTesting Mic #{index}...")
            r.adjust_for_ambient_noise(source)
            print(">>> SPEAK NOW! <<<")
            audio = r.listen(source, timeout=4)
            print("Heard something! Recognizing...")
            text = r.recognize_google(audio)
            print(f"SUCCESS: You said '{text}'")
            return True
    except Exception as e:
        print(f"Failed on Mic #{index}: {e}")
        return False

print("Enter the Mic Index number to test (e.g. 1):")
idx = int(input())test_mic(idx)
type check_mic_index.py