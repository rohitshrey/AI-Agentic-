import os
from dotenv import load_dotenv
from groq import Groq

# 🔐 Load environment variables from .env file
load_dotenv()

# 🔐 Get API key securely
api_key = os.getenv("GROQ_API_KEY")

# ⚠️ Safety check (very important)
if not api_key:
    raise ValueError("❌ GROQ_API_KEY not found. Please check your .env file")

# 🤖 Initialize Groq client
client = Groq(api_key=api_key)


def call_llm(prompt):
    try:
        print("⚡ Calling LLM...")

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )

        print("✅ LLM Response received")

        return response.choices[0].message.content

    except Exception as e:
        print("❌ LLM ERROR:", e)
        return '{"action": "escalate", "confidence": 0.3}'