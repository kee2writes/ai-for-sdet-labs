import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"

question = "In one sentence, why might a Fire TV fail to connect to Wi-Fi?"

for temp in [0.0, 1.0]:
    answers = []
    for run in range(5):
        response = client.models.generate_content(
            model=MODEL,
            contents=question,
            config=types.GenerateContentConfig(temperature=temp),
        )
        answers.append(response.text.strip())
        time.sleep(4)  # stay under the free tier's requests-per-minute limit

    print(f"\n=== temperature {temp}: {len(set(answers))} unique answers out of 5 ===")
    for i, answer in enumerate(answers, 1):
        print(f"{i}. {answer}")