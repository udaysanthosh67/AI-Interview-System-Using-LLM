
import os
import requests
from dotenv import load_dotenv


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

load_dotenv(os.path.join(BASE_DIR, ".env"))


# ============================================================
# GROQ API CONFIGURATION
# ============================================================

API_KEY = os.getenv("GROQ_API_KEY")

MODEL = "openai/gpt-oss-120b"

API_URL = "https://api.groq.com/openai/v1/chat/completions"


# ============================================================
# GENERATE AI FEEDBACK
# ============================================================

def generate_feedback(questions, answers):

    # Check API key
    if not API_KEY:
        return "ERROR: GROQ API KEY is missing. Check your .env file."

    # Check questions
    if not questions:
        return "ERROR: No interview questions found."

    # Prepare interview details
    interview_data = ""

    for index, question in enumerate(questions):

        answer = answers.get(index, "No Answer")

        interview_data += f"""
Question {index + 1}:
{question}

Candidate Answer:
{answer}

-----------------------------------
"""

    # Create AI prompt
    prompt = f"""
You are an expert AI Interview Evaluator.

Evaluate the candidate's interview answers carefully.

Give feedback in exactly this format:

OVERALL SCORE:
Give a score out of 10.

STRENGTHS:
Mention the candidate's strengths.

WEAKNESSES:
Mention areas that need improvement.

QUESTION-WISE FEEDBACK:
Give short feedback for each answer.

SUGGESTIONS:
Give practical suggestions to improve interview performance.

FINAL RESULT:
Give a short overall conclusion.

Interview Details:

{interview_data}
"""

    # Request headers
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # Request data
    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.5,
        "max_tokens": 3000
    }

    try:

        # Send request to Groq
        response = requests.post(
            API_URL,
            headers=headers,
            json=data,
            timeout=60
        )

        # Check API errors
        if response.status_code != 200:
            return (
                f"Groq API Error ({response.status_code}):\n"
                f"{response.text}"
            )

        # Read JSON response
        result = response.json()

        choices = result.get("choices", [])

        if not choices:
            return "ERROR: No feedback was generated."

        # Extract AI feedback
        feedback = choices[0]["message"]["content"]

        return feedback or "No feedback was generated."

    except requests.exceptions.Timeout:

        return "ERROR: Groq request timed out. Try again."

    except requests.exceptions.RequestException as error:

        return f"ERROR: Groq connection failed: {error}"

    except (KeyError, TypeError, ValueError) as error:

        return f"ERROR: Invalid Groq response: {error}"

    except Exception as error:

        return f"ERROR: {error}"
