import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Gemini 2.5 Model
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_response(user_input):

    structured_prompt = f"""
    You are an expert AI Career Advisor for students in India.

    Provide structured answers in the following format:

    1️⃣ Role Overview  
    2️⃣ Skills Required (Technical + Soft Skills)  
    3️⃣ Education Path  
    4️⃣ Salary in India (Entry, Mid, Senior)  
    5️⃣ Career Growth Opportunities  
    6️⃣ How to Start as a Beginner (Step-by-step roadmap)  

    Keep answers clear, professional, and beginner-friendly.

    Question: {user_input}
    """

    response = model.generate_content(structured_prompt)
    return response.text
