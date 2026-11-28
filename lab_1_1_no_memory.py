import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"


def ask(prompt):
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text.strip()


fact = ("In our Fire TV framework, the library method to connect to Wi-Fi "
        "is wifi_lib.join_network_v3(ssid, password).")
question = ("What is the library method in our Fire TV framework to connect "
            "to Wi-Fi? Answer in one line.")

print("CALL 1 - telling it the fact:")
print(ask(fact + " Reply with just 'Noted.'"))

print("\nCALL 2 - a new call, asking WITHOUT the fact:")
print(ask(question))

print("\nCALL 3 - the fact and the question in the SAME call:")
print(ask(fact + "\n\n" + question))