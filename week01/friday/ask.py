import anthropic
from dotenv import load_dotenv
import dotenv

load_dotenv()
client = anthropic.Client()

reply = client.messages.create(
    model='claude-haiku-5-5',
    max_tokens=200,
    messages=[{'role': 'user', 'content': "What's the capital of the United States?"}]
)
print(reply.content[0].text)
print(reply.usage)