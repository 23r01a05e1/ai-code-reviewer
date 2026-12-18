"""Core review logic. No Streamlit here, so it can be tested and reused."""
import json
import os
import re
import time

from google import genai

# Change this if Google renames or retires the model.
# Check https://ai.google.dev/gemini-api/docs/models
MODEL_NAME = "gemini-3.5-flash-lite"

PROMPT_TEMPLATE = """You are a careful senior code reviewer.
Review the {language} code below. Find real bugs only (logic errors, off-by-one,
wrong conditions, null/None handling, scope issues, wrong loop bounds, bad edge cases).
Do not invent problems. If the code is correct, return an empty bugs list.
Keep the function names and signatures unchanged in the fixed code.
Before answering, mentally test the code on edge cases: empty input, a single
element, odd and even lengths, negative numbers, and boundary values.
Report a bug if any of them gives a wrong result.

Return ONLY valid JSON in exactly this shape:
{{
  "summary": "one or two sentences on overall code quality",
  "bugs": [
    {{
      "line": <line number as integer, or null if unknown>,
      "severity": "low" | "medium" | "high",
      "issue": "short title of the bug",
      "explanation": "why it is a bug and what goes wrong",
      "fix": "how to fix it"
    }}
  ],
  "fixed_code": "the full corrected code"
}}

Code:
```
{code}
```
"""


def make_client(api_key=None):
    api_key = api_key or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set.")
    return genai.Client(api_key=api_key)


def clean_code(text):
    """Strip markdown fences if the model wrapped the code in them."""
    text = text.strip()
    match = re.match(r"^```[a-zA-Z0-9]*\n(.*?)\n```$", text, re.DOTALL)
    return match.group(1) if match else text


def review_code(client, code, language="Python", retries=3):
    prompt = PROMPT_TEMPLATE.format(language=language, code=code)
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config={"response_mime_type": "application/json", "temperature": 0.2},
            )
            break
        except Exception as e:
            msg = str(e)
            temporary = "503" in msg or "429" in msg or "UNAVAILABLE" in msg
            if temporary and attempt < retries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    result = json.loads(response.text)
    result["fixed_code"] = clean_code(result.get("fixed_code", ""))
    result.setdefault("bugs", [])
    return result
