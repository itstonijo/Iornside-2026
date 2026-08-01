"""
Step 1: Your first call to Claude.

There is no agent here yet. This is just: send text, get text back.
Run it, change the question, run it again. Get a feel for it.
"""

import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

response = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": "In two sentences: what makes an AI agent different from a chatbot?"}
    ],
)

print(response.content[0].text)
