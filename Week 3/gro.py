import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads GROQ_API_KEY from .env

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",  # swap for any active Groq model ID
    messages=[
        {"role": "system", "content": "Answer in two sentences."},
        {"role": "user", "content": "Explain what a token is."},
    ],
)

print(response.choices[0].message.content)
print(response.usage.prompt_tokens, response.usage.completion_tokens)