"""
Simple AI Chatbot — Streamlit + Groq
User asks a question, the LLM answers. That's it.
"""

import streamlit as st
from groq import Groq

# ---------- Page setup ----------
st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.title("💬 AI Chatbot")
st.caption("Ask me anything — powered by Groq (Llama 3.1)")

# ---------- Groq client ----------
# API key is read from Streamlit secrets (set in HF Spaces / Streamlit Cloud)
client = Groq(api_key=st.secrets["GROQ_API_KEY"])
MODEL = "llama-3.1-8b-instant"

# ---------- Chat history (kept in session) ----------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, friendly assistant. Answer clearly and concisely."}
    ]

# Show past messages (skip the hidden system prompt)
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- Handle new user input ----------
if prompt := st.chat_input("Type your question..."):
    # Save + show the user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get the LLM's answer (streamed)
    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model=MODEL,
            messages=st.session_state.messages,
            stream=True,
        )

        def token_generator():
            for chunk in stream:
                token = chunk.choices[0].delta.content
                if token:
                    yield token

        answer = st.write_stream(token_generator())

    # Save the answer to history
    st.session_state.messages.append({"role": "assistant", "content": answer})

# ---------- Sidebar: clear chat ----------
with st.sidebar:
    if st.button("🗑️ Clear chat"):
        st.session_state.messages = st.session_state.messages[:1]  # keep system prompt
        st.rerun()
