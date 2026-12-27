"""The web page.  Usage: python -m streamlit run web_chat.py"""
import json
import streamlit as st
from helpdesk import ask

st.title("IT Helpdesk Bot")
st.caption("Practice bot. Do not type passwords or private data.")

if "history" not in st.session_state:
    st.session_state.history = []  # the memory for the AI
    st.session_state.chat = []     # what we show on the page

if message := st.chat_input("Type your question"):
    answer = ask(st.session_state.history, message)
    st.session_state.chat += [("user", message), ("assistant", answer)]

for who, text in st.session_state.chat:
    st.chat_message(who).write(text)

with st.sidebar:
    st.write("Messages:", len(st.session_state.chat))
    st.download_button("Save chat", json.dumps(st.session_state.chat, indent=2, ensure_ascii=False), "chat.json")
    if st.button("New chat"):
        st.session_state.clear()
        st.rerun()
