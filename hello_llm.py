import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads GEMINI_API_KEY from your hidden .env file
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="In one sentence, what is a large language model?",
)

print(response.text)
print("Tokens used:", response.usage_metadata.total_token_count)