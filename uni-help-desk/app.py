import streamlit as st

import config
from llm import ask_llm
from rag import search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about university policies.")

if "messages" not in st.session_state:
    st.session_state.messages = []


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("Source: " + ", ".join(message["sources"]))


for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question...", max_chars=500)

if question:
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show(user_message)

    answer, sources = config.NOT_FOUND, []
    try:
        with st.spinner("Searching..."):
            chunks = search(question)
            if chunks:
                answer = ask_llm(question, chunks)
                if "couldn't find this" not in answer.lower():
                    sources = sorted({c["source"] for c in chunks})
    except Exception as error:
        print(error)
        answer = "Sorry, something went wrong. Please try again."

    reply = {"role": "assistant", "content": answer, "sources": sources}
    st.session_state.messages.append(reply)
    show(reply)
