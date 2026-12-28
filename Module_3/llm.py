
import requests
from pathlib import Path

# ==========================================
# LOAD GROQ API KEY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

API_KEY = ""

if ENV_FILE.exists():
    with open(ENV_FILE, "r", encoding="utf-8-sig") as file:
        for line in file:
            line = line.strip()

            if line.startswith("GROQ_API_KEY="):
                API_KEY = line.split("=", 1)[1].strip().strip('"').strip("'")
                break

# Check API key loading (does not reveal the key)
print("ENV FILE EXISTS:", ENV_FILE.exists())
print("GROQ API KEY LOADED:", bool(API_KEY))

# ==========================================
# GROQ MODEL
# ==========================================

MODEL = "openai/gpt-oss-120b"

# ==========================================
# GENERATE INTERVIEW QUESTIONS
# ==========================================

def generate_interview_questions(resume_text):

    if not API_KEY:
        return "ERROR: GROQ API KEY is not set. Check your .env file."

    if not resume_text:
        return "ERROR: Resume text is empty."

    prompt = f"""
You are an AI interview preparation assistant.

Analyze the following resume and generate exactly 10 interview questions.

Include:
1. Technical questions
2. Project-related questions
3. Resume-based questions
4. Basic HR questions

Number the questions from 1 to 10.

Resume:
{resume_text}
"""

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 2000
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code != 200:
            return "Groq API Error:\n" + response.text

        result = response.json()
        choices = result.get("choices", [])

        if not choices:
            return "No questions were generated."

        return choices[0].get("message", {}).get(
            "content",
            "No questions were generated."
        )

    except requests.exceptions.Timeout:
        return "Groq request timed out. Please try again."

    except requests.exceptions.RequestException as error:
        return "Groq connection error:\n" + str(error)

    except Exception as error:
        return "Error:\n" + str(error)