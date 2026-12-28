import requests


# ============================================================
# GROQ API KEY
# ============================================================

API_KEY = "***REMOVED***"


# ============================================================
# GROQ MODEL
# ============================================================

MODEL = "openai/gpt-oss-120b"


# ============================================================
# GENERATE AI FEEDBACK
# ============================================================

def generate_feedback(questions, answers):

    if not API_KEY or API_KEY == "YOUR_GROQ_API_KEY":
        return "ERROR: GROQ API KEY is not set."

    interview_data = ""

    for index, question in enumerate(questions):

        answer = answers.get(
            index,
            "No Answer"
        )

        interview_data += f"""
Question {index + 1}:
{question}

Candidate Answer:
{answer}

-----------------------------------
"""

    prompt = f"""
You are an expert AI Interview Evaluator.

Evaluate the candidate's interview answers.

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

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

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

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        if response.status_code != 200:

            return (
                "Groq API Error:\n"
                + response.text
            )

        result = response.json()

        choices = result.get(
            "choices",
            []
        )

        if not choices:

            return "No feedback was generated."

        message = choices[0].get(
            "message",
            {}
        )

        return message.get(
            "content",
            "No feedback was generated."
        )

    except requests.exceptions.Timeout:

        return (
            "Groq request timed out. "
            "Please try again."
        )

    except requests.exceptions.RequestException as error:

        return (
            "Groq connection error:\n"
            + str(error)
        )

    except Exception as error:

        return (
            "Error:\n"
            + str(error)
        )