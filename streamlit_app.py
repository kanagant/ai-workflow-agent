# streamlit_app.py (fixed for session_state)
import streamlit as st
import requests

st.set_page_config(page_title="AI Workflow Automation Agent (Demo)", layout="centered")
st.title("AI Workflow Automation Agent — Demo (Mocked LLM)")

st.markdown(
    "Paste an email thread on the left and click **Extract action items**. "
    "This demo uses a mocked LLM layer so no API key is required."
)

with st.sidebar:
    st.header("Demo controls")
    api_url = st.text_input("API URL", value="http://localhost:8000/extract")
    show_raw = st.checkbox("Show raw API JSON", value=False)

# Example text used by the callback
EXAMPLE_EMAIL = """Subject: Deployment timeline and tests

Hi team,

We need to finish the integration tests for the sensor ingest pipeline. Jordan, can you own the test harness? Please have the basic tests done by next Wednesday, April 14. Also, Alex should update the deploy script to include the new env var (SENSOR_REGION) before April 10. PM wants a demo the week of April 20 — we should prepare slides.

Thanks,
Morgan
"""

# Callback to load example into session_state safely
def load_example():
    st.session_state["email"] = EXAMPLE_EMAIL

# Create the text area widget with a key. If session state already has 'email', it'll be used.
email_text = st.text_area("Paste email thread here:", value=st.session_state.get("email", ""), height=300, key="email")

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("Extract action items"):
        if not email_text.strip():
            st.warning("Paste an email thread to analyze.")
        else:
            with st.spinner("Calling mock LLM..."):
                try:
                    resp = requests.post(api_url, json={"text": email_text}, timeout=15)
                except Exception as e:
                    st.error(f"Request failed: {e}")
                    st.stop()
            if resp.status_code == 200:
                data = resp.json()
                st.subheader("Summary")
                st.write(data.get("summary"))
                st.subheader("Action Items")
                for ai in data.get("action_items", []):
                    desc = ai.get("description") or ""
                    assignee = ai.get("assignee") or "Unassigned"
                    due = ai.get("due") or "No deadline"
                    priority = ai.get("priority") or "N/A"
                    st.markdown(f"- **{desc}** — assignee: *{assignee}*, due: *{due}*, priority: *{priority}*")
                    if ai.get("context"):
                        st.caption(ai.get("context"))
                st.subheader("Stakeholders")
                stakeholders = data.get("stakeholders", []) or []
                st.write(", ".join(stakeholders) if stakeholders else "None found")
                st.subheader("Deadlines")
                deadlines = data.get("deadlines", []) or []
                st.write(", ".join(deadlines) if deadlines else "None found")
                st.caption(f"Confidence: {data.get('confidence')}")
                if show_raw:
                    st.subheader("Raw API output")
                    st.json(data)
            else:
                st.error(f"API error: {resp.status_code} - {resp.text}")

with col2:
    st.info("Example email (click to load into the text area):")
    st.button("Load example email", on_click=load_example)
    st.write("You can edit the loaded example or paste your own email.")