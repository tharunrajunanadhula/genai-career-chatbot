class PromptBuilder:

    @staticmethod
    def build_prompt(user_input: str, history: str) -> str:

        greetings = ["hi", "hello", "hey", "thanks", "thank you"]

        if user_input.lower().strip() in greetings:
            return f"""
You are a friendly AI Career Advisor for students in India.

Respond naturally and briefly to this message:

User: {user_input}
"""

        return f"""
You are an expert Career Advisor helping students in India.

Conversation History:
{history}

Respond strictly in this format:

1️⃣ Role Overview  
2️⃣ Skills Required  
3️⃣ Tools to Learn  
4️⃣ Step-by-Step Roadmap  
5️⃣ Salary Insight (India)  
6️⃣ Interview Preparation Tips  
7️⃣ Final Advice  

Question: {user_input}
"""
