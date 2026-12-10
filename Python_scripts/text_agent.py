# Text Classification Agent Script
# This script uses OpenAI's API to classify input text as either "spam" or "not_spam".

from openai import OpenAI

# Initialize client (uses OPENAI_API_KEY from environment)
client = OpenAI()

# -----------------------------
# Text Classification Agent
# -----------------------------
def classify_text(text: str) -> str:
    policy = """
    You are a Text Classification Agent.

    Goal:
    - Classify the input text into one of the allowed labels.

    Allowed Labels:
    - spam
    - not_spam

    Rules:
    - Read the input text.
    - Choose the single best label.
    - Output ONLY the label.
    - Do not explain.
    - Do not add punctuation.
    - Do not output anything else.
    """

    response = client.chat.completions.create(
        model="gpt-6-luna",
        temperature=0,
        messages=[
            {"role": "system", "content": policy},
            {"role": "user", "content": text}
        ],
        max_tokens=50,

    )

    return (response.choices[0].message.content or "").strip()

# -----------------------------
# User Prompt Interface
# -----------------------------
if __name__ == "__main__":
    user_input = input("Enter text to classify: ")
    result = classify_text(user_input)
    print("Classification:", result)
