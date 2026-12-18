# AI Code Reviewer & Bug Fixer

A Streamlit web app that uses the Google Gemini API to find bugs in pasted code, explain each one, and return a corrected version. The project includes an automated evaluation that runs the AI's fixes against unit tests, so accuracy is measured, not guessed.

## Features
- Structured JSON output from the model: line number, severity, explanation and fix for each bug
- Supports Python, Java, C++, C and JavaScript
- Corrected code shown next to the explanation
- Automatic retries on temporary API errors (503 / 429)
- Evaluation script that verifies fixes by actually running them

## Tech stack
Python 3.12, Streamlit, Google Gemini API (`google-genai`), model `gemini-3.5-flash-lite`

## Project structure
```
app.py            Streamlit user interface
reviewer.py       Prompt, Gemini call, JSON parsing, retry logic
cases.py          10 buggy Python snippets, each with unit-test asserts
eval.py           Runs the reviewer on every case and checks the fixed code
requirements.txt  Dependencies
```

## Run locally
1. Install Python 3.9 or newer
2. `pip install -r requirements.txt`
3. Get a free API key from Google AI Studio
4. Set it as an environment variable:
   - Windows (Command Prompt): `set GEMINI_API_KEY=your_key`
   - Mac/Linux: `export GEMINI_API_KEY=your_key`
5. `streamlit run app.py`

Never commit your API key. For deployment, store it in Streamlit secrets.

## Evaluation
`eval.py` sends 10 buggy snippets (off-by-one, wrong conditions, empty input, mutable default argument, binary search bounds, and others) to the reviewer. It then runs the AI's corrected code against unit-test asserts in a separate process. A case passes only if the fixed code passes its tests.

| Run | Change | Score |
|---|---|---|
| 1 | Baseline | 8/10 (one failure was a temporary 503 API error, not a model error) |
| 2 | Added retry logic for temporary API errors | 9/10 |
| 3 | Added a general "test edge cases mentally" instruction to the prompt | 9/10 (no change) |

**Remaining failure:** the model does not detect a palindrome check that breaks on odd-length strings (`s[:half] == s[half:][::-1]` fails for `"racecar"`). It reports no bugs for that snippet.

Results come from a small test set of 10 snippets I wrote myself, so they show the tool's behavior but are not a rigorous benchmark.

## Limitations
- The model can miss subtle bugs or suggest wrong fixes. Always run and test the corrected code.
- The evaluation covers Python only.
- Long files may exceed the model's context limit.
- On the free API tier, prompts may be used by Google, so do not paste confidential code.

## Possible improvements
- Generate unit tests automatically and run the fix before showing it to the user
- Support multi-file projects
- Compare several models on the same test set
