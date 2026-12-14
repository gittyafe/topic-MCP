import streamlit as st
import requests

st.set_page_config(layout="wide")
st.title("🤖 Python Gemini Chatbot")

API_TOPIC = "http://127.0.0.1:8000/chat_topic"
API_ANSWER = "http://127.0.0.1:8000/chat_answers"

# Keep the questions in session_state
if "questions" not in st.session_state:
    st.session_state.questions = None

# Send an answer to the backend for grading
def send_answer(question, answer):
    payload = {
        "question": {
            "question": question,
            "answer": answer
        }
    }
    response = requests.post(API_ANSWER, json=payload)
    if response.status_code == 200:
        return response.json()
    return None


# No questions yet: show the topic input
if st.session_state.questions is None:
    topic = st.text_input("Insert your topic:")

    if st.button("Send"):
        if topic:
            with st.spinner("Thinking..."):
                response = requests.post(API_TOPIC, json={"topic": topic})
                if response.status_code == 200:
                    st.session_state.questions = response.json()
                    st.rerun()
                else:
                    st.error("Error fetching questions.")
        else:
            st.warning("Please enter a topic.")

# Questions received: show them side by side
else:
    q = st.session_state.questions

    col1, col2, col3 = st.columns(3)

    # ---------------- EASY ----------------
    with col1:
        st.subheader("Easy")
        st.info(q["easy"])
        easy_answer = st.text_area("Your answer:", key="easy_ans")

        if st.button("Submit Easy"):
            with st.spinner("Thinking..."):
                result = send_answer(q["easy"], easy_answer)
                if result:
                    score = result["score"]
                    feedback = result["feedback"]

                    bg = "#d4edda" if score >= 7 else "#fff3cd" if score >= 4 else "#f8d7da"

                    st.markdown(
                        f"""
                        <div style="padding:10px; border-radius:8px; background:{bg}">
                            <b>Score:</b> {score}<br>
                            <b>Feedback:</b> {feedback}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    # ---------------- MEDIUM ----------------
    with col2:
        st.subheader("Medium")
        st.info(q["medium"])
        medium_answer = st.text_area("Your answer:", key="medium_ans")

        if st.button("Submit Medium"):
            with st.spinner("Thinking..."):
                result = send_answer(q["medium"], medium_answer)
                if result:
                    score = result["score"]
                    feedback = result["feedback"]

                    bg = "#d4edda" if score >= 7 else "#fff3cd" if score >= 4 else "#f8d7da"

                    st.markdown(
                        f"""
                        <div style="padding:10px; border-radius:8px; background:{bg}">
                            <b>Score:</b> {score}<br>
                            <b>Feedback:</b> {feedback}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    # ---------------- HARD ----------------
    with col3:
        st.subheader("Hard")
        st.info(q["hard"])
        hard_answer = st.text_area("Your answer:", key="hard_ans")

        if st.button("Submit Hard"):
            with st.spinner("Thinking..."):
                result = send_answer(q["hard"], hard_answer)
                if result:
                    score = result["score"]
                    feedback = result["feedback"]

                    bg = "#d4edda" if score >= 7 else "#fff3cd" if score >= 4 else "#f8d7da"

                    st.markdown(
                        f"""
                        <div style="padding:10px; border-radius:8px; background:{bg}">
                            <b>Score:</b> {score}<br>
                            <b>Feedback:</b> {feedback}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    st.markdown("---")

    # Finish button
    if st.button("Finish"):
        st.session_state.questions = None
        st.rerun()
