import speech_recognition as sr

# List all available microphones
print("Available microphones:")
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"  [{i}] {name}")

r = sr.Recognizer()
r.energy_threshold = 300
r.dynamic_energy_threshold = True

# Use the alsa_input device (PipeWire)
mic_index = None
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    if "alsa_input" in name.lower() or "pipewire" in name.lower() or "pulse" in name.lower():
        mic_index = i
        print(f"\n✅ Using mic: [{i}] {name}")
        break

with sr.Microphone(device_index=mic_index) as source:
    print("\n🎙️  Adjusting for ambient noise... please wait")
    r.adjust_for_ambient_noise(source, duration=2)
    print("✅  Ready! Speak now (you have 8 seconds)...")
    audio = r.listen(source, timeout=8, phrase_time_limit=6)

try:
    text = r.recognize_google(audio)
    print(f"\n✅  You said: '{text}'")
except sr.UnknownValueError:
    print("❌  Couldn't understand — try speaking louder and closer to mic")
except sr.RequestError as e:
    print(f"❌  Google STT error: {e}")