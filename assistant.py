import speech_recognition as sr
import pyttsx3
from aws_commands import list_s3_buckets, list_ec2_instances, list_iam_users, get_region, get_aws_identity
from brain import parse_intent

# Text to speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 165)

def speak(text):
    print(f"\n🤖 Assistant: {text}\n")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.dynamic_energy_threshold = True

    with sr.Microphone(device_index=None) as source:
        print("🎙️  Listening... (speak now)")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=6)
            text = r.recognize_google(audio)
            print(f"✅  You said: '{text}'")
            return text
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            print(f"❌ STT Error: {e}")
            return None

def handle_intent(intent):
    if intent == "LIST_S3_BUCKETS":
        return list_s3_buckets()
    elif intent == "LIST_EC2_INSTANCES":
        return list_ec2_instances()
    elif intent == "LIST_IAM_USERS":
        return list_iam_users()
    elif intent == "GET_REGION":
        return get_region()
    elif intent == "GET_IDENTITY":
        return get_aws_identity()
    else:
        return "Sorry, I didn't understand that AWS command. Please try again."

def main():
    speak("Hello Jaswanth! Your AWS voice assistant is ready. What would you like to know?")

    while True:
        print("\n" + "─"*50)
        print("💬  Say a command or say 'exit' to quit")
        print("─"*50)

        user_text = listen()

        if user_text is None:
            print("⏳  Didn't catch that, listening again...")
            continue

        if "exit" in user_text.lower() or "stop" in user_text.lower() or "quit" in user_text.lower():
            speak("Goodbye Jaswanth! Keep building great things.")
            break

        print(f"🧠  Parsing intent...")
        intent = parse_intent(user_text)
        print(f"🎯  Intent: {intent}")

        result = handle_intent(intent)
        speak(result)

if __name__ == "__main__":
    main()