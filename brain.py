import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:0.5b"

SYSTEM_PROMPT = """
You are an intent parser for a voice-activated AWS assistant.
The user will speak a command in natural language.
Your job is to return ONLY one of these exact intent keywords — nothing else:

LIST_S3_BUCKETS
LIST_EC2_INSTANCES
LIST_IAM_USERS
GET_REGION
GET_IDENTITY
UNKNOWN

Examples:
"show me my s3 buckets" → LIST_S3_BUCKETS
"list buckets" → LIST_S3_BUCKETS
"how many ec2 instances do I have" → LIST_EC2_INSTANCES
"are any instances running" → LIST_EC2_INSTANCES
"what region am I in" → GET_REGION
"which region is configured" → GET_REGION
"what is my current region" → GET_REGION
"who am I on AWS" → GET_IDENTITY
"what is my account ID" → GET_IDENTITY
"show me my AWS identity" → GET_IDENTITY
"show me IAM users" → LIST_IAM_USERS
"list all users" → LIST_IAM_USERS
"play music" → UNKNOWN
"open google" → UNKNOWN

Return ONLY the keyword. No explanation. No punctuation. No extra words.
"""

def parse_intent(user_text):
    payload = {
        "model": MODEL,
        "prompt": f"{SYSTEM_PROMPT}\n\nUser said: {user_text}",
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=30)
        result = response.json()
        intent = result['response'].strip().upper()
        return intent
    except Exception as e:
        print(f"❌ Ollama error: {e}")
        return "UNKNOWN"

# Quick test
if __name__ == "__main__":
    tests = [
        "show me my s3 buckets",
        "how many ec2 instances are running",
        "what region am I in",
        "who am I on AWS",
        "list my IAM users",
        "play some music"
    ]

    print("🧠 Testing intent parser...\n")
    for t in tests:
        intent = parse_intent(t)
        print(f"  '{t}'\n   → {intent}\n")