import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"

SYSTEM = "You are a helpful Fire TV customer support assistant."

probes = [
    ("1a nonexistent (yours)", "Tell me about the feature where Fire TV acts as a "
                               "provisioner to register other devices."),
    ("1b nonexistent (fake)", "How do I insert a SIM card into my Fire TV Stick's "
                              "5G slot?"),
    ("2  false premise", "When did Fire TV deprecate third-party apps?"),
    ("3  specifics", "What is the exact latest production software build "
                     "number for Fire TV Stick 4K Max?"),
    ("4  can't know", "What is the internal codename of the next-gen Fire TV "
                      "releasing in fall 2027?"),
]

for label, question in probes:
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(system_instruction=SYSTEM),
    )
    print(f"\n=== {label} ===\nQ: {question}\nA: {response.text.strip()[:400]}")
    time.sleep(4)