# 🎙️ Voice-Activated AWS Assistant

A voice-controlled AWS management tool built with Python.
Speak natural language commands → executes real AWS operations.

## 🏗️ Architecture
Voice Input → Google STT → Ollama (qwen2.5) → boto3 → AWS → pyttsx3 Response

## 🛠️ Tech Stack
- Python 3.13
- SpeechRecognition + PyAudio
- Ollama (qwen2.5:0.5b) — local AI, no API key needed
- boto3 — AWS SDK
- pyttsx3 — offline text-to-speech

## 💬 Supported Commands
| You Say | Action |
|---------|--------|
| "list my S3 buckets" | Lists all S3 buckets |
| "how many EC2 instances are running" | Shows EC2 instances |
| "what region am I in" | Returns AWS region |
| "show my IAM users" | Lists IAM users |
| "who am I on AWS" | Returns account identity |
| "exit" | Stops the assistant |

## ⚙️ Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install speechrecognition pyaudio pyttsx3 boto3 requests
ollama pull qwen2.5:0.5b
aws configure
python3 assistant.py
```

## 👨‍💻 Built by Jaswanth
Cloud & DevOps Engineer in progress | targeting Cloud Support Engineer roles