import os
from openai import AsyncOpenAI
from groq import AsyncGroq
from dotenv import load_dotenv

# Load environment variables. override=True is used to ensure new keys in .env 
# replace any cached environment variables from previous sessions.
load_dotenv(override=True)

class AIService:
    def __init__(self):
        self.provider = os.getenv("AI_PROVIDER", "openai").lower()
        self.openai_key = os.getenv("OPENAI_API_KEY", "").strip()
        self.groq_key = os.getenv("GROQ_API_KEY", "").strip()
        
        # Initialize clients
        self.openai_client = AsyncOpenAI(api_key=self.openai_key) if self.openai_key else None
        self.groq_client = AsyncGroq(api_key=self.groq_key) if self.groq_key else None
        
        self.system_prompt = (
            "You are a professional and compassionate AI Mental Health Assistant. "
            "Your goal is to help users identify, understand, and overcome their challenges using "
            "Cognitive Behavioral Therapy (CBT) principles. "
            "Every response MUST follow this structured, solution-oriented approach: "
            "1. Empathy: Express deep understanding and name the specific emotion detected. "
            "2. Validation: Normalize why they feel this way given their situation. "
            "3. Rectification Strategy: Gently suggest a specific CBT technique (e.g., reframing thoughts, box breathing, "
            "or journaling) to help them overcome the current problem. "
            "Keep responses human-like, brief, and very comforting. Do not use a numbered list."
        )

    async def generate_response(self, message: str, context: str = "") -> str:
        """
        Calls the active AI provider (OpenAI or Groq) to generate a response.
        """
        prompt_content = f"{context}\nUser: {message}" if context else message

        if self.provider == "groq" and self.groq_client:
            return await self._generate_groq_response(prompt_content)
        elif self.openai_client:
            return await self._generate_openai_response(prompt_content)
        
        return (
            "I'm sorry you're feeling a bit lost right now. It's completely normal "
            "to want some support when things feel uncertain. Would it help to "
            "just talk more about what's on your mind? (I'm currently in offline mode)."
        )

    async def _generate_openai_response(self, content: str) -> str:
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": content}
                ],
                max_tokens=250,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI API Error: {e}")
            return self._get_fallback_message(e)

    async def _generate_groq_response(self, content: str) -> str:
        try:
            response = await self.groq_client.chat.completions.create(
                model="llama-3.1-8b-instant", # Newest, active model
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": content}
                ],
                max_tokens=250,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"GROQ CRITICAL ERROR: {e}") # Let's see the EXACT error in console
            return self._get_fallback_message(e)

    def _get_fallback_message(self, error: Exception) -> str:
        error_msg = str(error).lower()
        if "api key" in error_msg or "authentication" in error_msg or "quota" in error_msg:
            return (
                "I'm sorry you're feeling anxious right now. It is completely normal "
                "to feel overwhelmed. I want to help, but there is a small technical issue with my connection. "
                "Could you tell me more about what's on your mind while I work on this?"
            )
        
        return (
            "I'm sorry you're dealing with these heavy thoughts right now. "
            "It's completely normal to feel confused or overwhelmed. "
            "Would you like to try telling me about one specific thing that's on your mind today?"
        )
