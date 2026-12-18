import json

import streamlit as st

from reviewer import make_client, review_code

st.set_page_config(page_title="AI Code Reviewer", page_icon="🐞", layout="wide")
st.title("🐞 AI Code Reviewer & Bug Fixer")
st.caption("Paste code, get bugs explained and a corrected version. Always run the fix yourself before trusting it.")


def get_client():
    try:
        key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        key = None
    try:
        return make_client(key)
    except RuntimeError as e:
        st.error(f"{e} Set it as an environment variable or in Streamlit secrets.")
        st.stop()


language = st.selectbox("Language", ["Python", "Java", "C++", "C", "JavaScript"])
code = st.text_area("Paste your code here", height=300)

if st.button("Review code", type="primary"):
    if not code.strip():
        st.warning("Paste some code first.")
        st.stop()

    client = get_client()
    with st.spinner("Reviewing..."):
        try:
            result = review_code(client, code, language)
        except json.JSONDecodeError:
            st.error("The model returned invalid JSON. Try again.")
            st.stop()
        except Exception as e:
            st.error(f"API error: {e}")
            st.stop()

    st.subheader("Summary")
    st.write(result.get("summary", ""))

    bugs = result["bugs"]
    st.subheader(f"Bugs found: {len(bugs)}")
    if not bugs:
        st.success("No bugs found.")
    for bug in bugs:
        icon = {"high": "🔴", "medium": "🟠", "low": "🟡"}.get(bug.get("severity", "low"), "🟡")
        line = bug.get("line")
        title = f"{icon} {bug.get('issue', 'Issue')}" + (f" (line {line})" if line else "")
        with st.expander(title, expanded=True):
            st.write(bug.get("explanation", ""))
            st.markdown(f"**Fix:** {bug.get('fix', '')}")

    st.subheader("Corrected code")
    st.code(result["fixed_code"], language=language.lower())
