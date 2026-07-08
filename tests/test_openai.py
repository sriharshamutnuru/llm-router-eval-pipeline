from litellm import completion
import os
from dotenv import load_dotenv

load_dotenv()

response = completion(
    model="gpt-5",
    messages=[
        {
            "role": "user",
            "content": "Say Hello"
        }
    ]
)

print(response.choices[0].message.content)