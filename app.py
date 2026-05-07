import streamlit as st
from ollama import chat

st.title("Chat with Llama 3 (via Ollama)")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Handle user input
if prompt := st.chat_input("Ask me anything!"):

    # Add user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Get response from Ollama
    response = chat(
        model="llama3.2:latest",
        messages=st.session_state.messages,
        stream=False
    )

    # Extract assistant message
    assistant_msg = response["message"]["content"]

    # Save assistant message
    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_msg}
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.write(assistant_msg)