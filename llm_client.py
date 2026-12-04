"""Reusable LLM client: retries with backoff, finish-reason check, call logging."""
import json
import os
import random
import time
from datetime import datetime, timezone

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
_client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

DEFAULT_MODEL = "gemini-3.5-flash-lite"
RETRYABLE_CODES = {429, 500, 503}
MAX_ATTEMPTS = 4
LOG_FILE = "logs/llm_calls.jsonl"


def ask(prompt, system=None, model=DEFAULT_MODEL,
        temperature=0.7, max_output_tokens=512):
    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
        max_output_tokens=max_output_tokens,
    )

    for attempt in range(1, MAX_ATTEMPTS + 1):
        start = time.perf_counter()
        try:
            response = _client.models.generate_content(
                model=model, contents=prompt, config=config)
            break                                   # success: leave the retry loop
        except errors.APIError as e:
            if e.code not in RETRYABLE_CODES or attempt == MAX_ATTEMPTS:
                _log({"model": model, "prompt": prompt[:200],
                      "error": e.code, "attempts": attempt})
                raise                               # don't retry: fail fast
            wait = 2 ** (attempt - 1) + random.uniform(0, 0.5)  # 1s, 2s, 4s + jitter
            print(f"  attempt {attempt} failed ({e.code}); retrying in {wait:.1f}s")
            time.sleep(wait)

    finish = response.candidates[0].finish_reason
    usage = response.usage_metadata
    result = {
        "text": response.text or "",
        "finish_reason": finish.name if finish else None,
        "complete": finish == types.FinishReason.STOP,   # your allow-list check
        "input_tokens": usage.prompt_token_count,
        "output_tokens": usage.candidates_token_count,
        "latency_s": round(time.perf_counter() - start, 2),
        "attempts": attempt,
    }
    _log({"model": model, "temperature": temperature,
          "prompt": prompt[:200], **result})
    return result


def _log(record):
    os.makedirs("logs", exist_ok=True)
    record["time"] = datetime.now(timezone.utc).isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")
