import requests
import streamlit as st

st.title("AI Agent")

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

question = st.chat_input("Ask something")

if question:
    st.chat_message("user").write(question)
    r = requests.post("http://127.0.0.1:8000/chat", params={"message": question})
    answer = r.json()["response"]
    st.chat_message("assistant").write(answer)
    st.session_state.history += [("user", question), ("assistant", answer)]