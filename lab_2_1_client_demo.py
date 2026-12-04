from llm_client import ask

print("1) Normal call")
r = ask("In one sentence, how do I restart a Fire TV Stick?")
print(r)
assert r["complete"], f"Answer did not finish normally: {r['finish_reason']}"

print("\n2) Tiny output cap")
r = ask("Explain step by step how to pair a Fire TV remote.", max_output_tokens=20)
print(r)

print("\n3) Wrong model name")
try:
    ask("Hello", model="gemini-does-not-exist")
except Exception as e:
    print("Raised:", type(e).__name__, getattr(e, "code", ""))
