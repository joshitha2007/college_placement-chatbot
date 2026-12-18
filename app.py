import streamlit as st
from chatbot import get_answer

st.title("College Placement Chatbot")
st.write("Ask me about eligibility, drives, documents, process...")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Type your question here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = get_answer(user_input)
        st.write(answer)
    
    st.session_state.messages.append({"role": "assistant", "content": answer})