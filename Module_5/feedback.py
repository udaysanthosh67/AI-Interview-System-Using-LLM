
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
        return "ERROR: GROQ_API_KEY not found in .env file."

    # Check questions
    if not questions:
        return "ERROR: No interview questions found."

    # Check answers
    if not answers:
        return "ERROR: No interview answers found."

    # Prepare interview information
    interview_data = ""

    for i, (question, answer) in enumerate(
        zip(questions, answers), start=1
    ):
        interview_data += f"""
Question {i}: {question}

Candidate Answer: {answer}

"""

    # ========================================================
    # AI PROMPT
    # ========================================================

    prompt = f"""
You are an experienced technical interviewer and
professional interview evaluator.

Evaluate the following candidate interview answers.

{interview_data}

Provide detailed feedback using these sections:

1. Overall Performance
2. Technical Knowledge
3. Communication Skills
4. Answer Quality
5. Strengths
6. Weaknesses
7. Areas for Improvement
8. Suggestions for Better Answers
9. Final Interview Score (out of 10)
10. Final Recommendation

Give honest, constructive and beginner-friendly feedback.

Evaluate each answer based on correctness, clarity,
relevance and technical understanding.

Do not invent information about the candidate.
"""

    # ========================================================
    # API HEADERS
    # ========================================================

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    # ========================================================
    # API REQUEST DATA
    # ========================================================

    payload = {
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

    # ========================================================
    # SEND REQUEST TO GROQ
    # ========================================================

    try:

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        # Check HTTP errors
        response.raise_for_status()

        # Convert response into JSON
        result = response.json()

        # Extract AI feedback
        feedback = result["choices"][0]["message"]["content"]

        if not feedback:
            return "ERROR: Groq returned an empty feedback response."

        return feedback

    # ========================================================
    # ERROR HANDLING
    # ========================================================

    except requests.exceptions.Timeout:

        return "ERROR: Groq API request timed out. Try again."

    except requests.exceptions.HTTPError:

        if response.status_code == 401:
            return "ERROR: Invalid Groq API key. Check your .env file."

        elif response.status_code == 429:
            return "ERROR: Groq API rate limit exceeded. Try later."

        elif response.status_code == 400:
            return "ERROR: Invalid API request. Check model and payload."

        else:
            return (
                f"ERROR: Groq API returned "
                f"{response.status_code}: {response.text}"
            )

    except requests.exceptions.ConnectionError:

        return "ERROR: Unable to connect to Groq API. Check internet."

    except (KeyError, IndexError, ValueError):

        return "ERROR: Invalid response received from Groq API."

    except requests.exceptions.RequestException as e:

        return f"ERROR: API request failed: {str(e)}"

    except Exception as e:

        return f"ERROR: Unexpected error: {str(e)}"
