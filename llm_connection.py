
from openai import OpenAI

# Initialize Ollama client
client = OpenAI(
    base_url="http://ollama-learning:11434/v1",
    api_key="ollama"
)

# Test connection
response = client.chat.completions.create(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "Hello! Explain LLM in one sentence."
        }
    ]
)

print(response.choices[0].message.content)
