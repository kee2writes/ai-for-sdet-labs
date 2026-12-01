import math
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
EMBED_MODEL = "gemini-embedding-001"


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    len_a = math.sqrt(sum(x * x for x in a))
    len_b = math.sqrt(sum(y * y for y in b))
    return dot / (len_a * len_b)


query = "Wi-Fi keeps disconnecting"
others = [
    "network connection drops frequently",
    "Wi-Fi password reset steps",
    "how to bake bread",
    "Bluetooth remote not pairing",
]

result = client.models.embed_content(model=EMBED_MODEL, contents=[query] + others)
vectors = [e.values for e in result.embeddings]
print(f"Each embedding has {len(vectors[0])} numbers\n")

scores = [(cosine(vectors[0], v), text) for v, text in zip(vectors[1:], others)]
for score, text in sorted(scores, reverse=True):
    print(f"{score:.3f}  {text}")