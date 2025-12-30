import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# OpenRouter API endpoint
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Get API key from environment
API_KEY = os.getenv("API_KEY")

def ask_ai(question):
    """Send a question to the AI and get a response."""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",  # You can change this to other models
        "messages": [
            {"role": "user", "content": question}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=data)
    result = response.json()

    return result["choices"][0]["message"]["content"]


# Main program
if __name__ == "__main__":
    print("Simple AI Demo using OpenRouter")
    print("-" * 35)

    question = input("Ask the AI anything: ")

    print("\nThinking...")
    answer = ask_ai(question)

    print(f"\nAI Response:\n{answer}")
