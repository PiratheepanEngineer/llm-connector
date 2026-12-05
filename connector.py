import instructor

from openai import OpenAI
from pydantic import BaseModel

class UserInfo(BaseModel):
    name: str
    age: int

# Connect Instructor to local Ollama
client = instructor.from_provider(
    "ollama/llama3.2",
    base_url="http://localhost:11434/v1",
    mode=instructor.Mode.JSON
)

user = client.messages.create(
    max_tokens=1024,
    messages=[{"role": "user", "content": "Ram is 30 years old."}],
    response_model=UserInfo,
)

print(f"Name: {user.name}")
print(f"Age: {user.age}")