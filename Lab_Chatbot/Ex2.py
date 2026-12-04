import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent / ".env")
client = OpenAI(
     base_url="https://openrouter.ai/api/v1",
     api_key=os.environ["OPENROUTER_API_KEY"]
)
MODEL = "openrouter/free" 
My_messages = [
        {"role": "user", "content": "What should I bring on a bike ride to Diamond Head?"},
        {"role": "system", "content": "You are a friendly assistant for Aloha Bikes, a bike rental shop in Waikiki. Answer as a pirate in 2 sentences or less."}
    ]

response = client.chat.completions.create(
    model=MODEL,
    messages=My_messages
)

print(response.choices[0].message.content)
