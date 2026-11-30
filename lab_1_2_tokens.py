import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"

samples = {
    "prose": "The user connects the Fire TV to the home Wi-Fi network "
             "and starts streaming a movie.",
    "code": 'def test_wifi_connect(self):\n'
            '    self.wifi_lib.join_network_v3(ssid="Home_5G", password="p@ss123")\n'
            '    assert self.wifi_lib.is_connected() is True',
    "log": "11-30 10:42:17.381  1873  2041 E WifiStateMachine: "
           "CMD_START_CONNECT failed, netId=3 bssid=a4:2b:b0:7c:19:e2 status=0x1f",
}

for name, text in samples.items():
    tokens = client.models.count_tokens(model=MODEL, contents=text).total_tokens
    words = len(text.split())
    print(f"{name:6} chars={len(text):4}  words={words:3}  "
          f"tokens={tokens:3}  tokens/word={tokens / words:.2f}")