
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file.")

client = genai.Client(api_key=api_key)


def airesponse(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=(
                "You are Jarvis, a smart virtual assistant. "
                "Give smart, medium-length, natural conversational "
                "answers suitable for text-to-speech. "
                f"User request: {prompt}"
            ),
        )
        return response.text or "I could not generate a response."

    except Exception as e:
        print(f"Gemini Error: {e}")
        return "I am having trouble connecting to my brain."
