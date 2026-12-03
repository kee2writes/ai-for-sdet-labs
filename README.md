# AI for SDET Labs

Hands-on labs from my AI-for-testing course: how LLMs work, and how to test AI products.
All labs use Python and the Gemini API.

## Module 1: How LLMs work

| Lab | What it shows | Key finding |
| --- | --- | --- |
| `hello_llm.py` | First API call and token usage | One short Q&A used 41 tokens |
| `lab_1_1_no_memory.py` | API calls are stateless | Without context, the model invented a library method name instead of saying it didn't know |
| `lab_1_2_tokens.py` | Token cost of prose vs. code vs. device logs | Logs used ~1.7 chars/token vs. ~4.25 for English, so logs fill the context window fastest |
| `lab_1_2_long_context.py` | Does a system rule survive a long conversation? | Rule held up to ~17k tokens (1 run per size, a weak signal); also found that a keyword check can give a false pass |
| `lab_1_3_embeddings.py` | Embeddings and cosine similarity | Meaning ranked correctly, but scores sat in a narrow band (unrelated text still scored 0.48), so duplicate-detection thresholds must be tuned on known pairs |
| `lab_1_4_temperature.py` | Same question, 5 runs, temperature 0 vs. 1 | Temperature 0 still gave 5 differently worded answers, so never assert exact text on LLM output |
| `lab_1_5_hallucination_probes.py` | Probes: nonexistent features, false premises, specifics, unknowables | The riskiest failure was a blended answer: real technologies mixed with an invented feature name |

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install