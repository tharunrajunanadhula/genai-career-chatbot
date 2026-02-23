import os
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted
from utils.logger import get_logger

# Initialize logger
logger = get_logger()

# Configure API Key from environment variable
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")

genai.configure(api_key=GEMINI_API_KEY)

# Initialize model
model = genai.GenerativeModel("gemini-2.5-flash")


def build_structured_prompt(user_query: str) -> str:
    """
    Builds a structured career guidance prompt.
    """
    return f"""
You are an AI Career Advisor for students in India.

Provide structured guidance in the following format:

1️⃣ Role Overview  
2️⃣ Required Skills  
3️⃣ Learning Roadmap  
4️⃣ Salary Insights (India)  
5️⃣ Future Scope  

User Question:
{user_query}

Provide clear, structured, and concise answers.
"""


def generate_response(user_query: str) -> str:
    """
    Generates AI response using Gemini model.
    Handles quota and API errors gracefully.
    """
    try:
        structured_prompt = build_structured_prompt(user_query)

        response = model.generate_content(structured_prompt)

        if response and response.text:
            logger.info("Response generated successfully.")
            return response.text
        else:
            logger.warning("Empty response received from Gemini.")
            return "⚠️ Unable to generate response at the moment. Please try again."

    except ResourceExhausted:
        logger.error("Gemini API quota exceeded.")
        return "🚫 Daily API quota exceeded. Please try again tomorrow."

    except Exception as e:
        logger.exception("Unexpected error occurred while generating response.")
        return "⚠️ Something went wrong while contacting the AI service. Please try again later."
