import os

import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

require_login()
st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

dataset = st.selectbox("Dataset", ["IT", "Cybersecurity", "AI"])
table = {"IT": "it", "Cybersecurity": "cybersecurity", "AI": "ai"}[dataset]

key = os.environ.get("AI_API_KEY")
if not key:
    try:
        key = st.secrets["AI_API_KEY"]
    except Exception:
        key = None
if not key:
    st.info("Add your AI API key to `.streamlit/secrets.toml`.")
    st.stop()

conn = connect_database()
df = get_all_records(conn, table)
conn.close()
if df.empty:
    st.info("The database is empty. Run `python load_data.py` first.")
    st.stop()

chat_key = f"chat_{table}"
if chat_key not in st.session_state:
    st.session_state[chat_key] = []

for message in st.session_state[chat_key]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input(f"Ask a question about the {dataset} data")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.spinner("Thinking..."):
        answer = ask_ai(question, df, key, st.session_state[chat_key])
    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state[chat_key] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

if st.session_state[chat_key] and st.button("Clear chat"):
    st.session_state[chat_key] = []
    st.rerun()
