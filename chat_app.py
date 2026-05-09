import streamlit as st


st.set_page_config(page_title="ChatGPT-like App", page_icon="💬")

st.title("ChatGPT-like App")
st.caption("A simple Streamlit chat app without using any external LLM or API.")


def generate_mock_reply(user_message):
    message = user_message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you today?"

    elif "streamlit" in message:
        return "Streamlit is a Python library used to build interactive web apps quickly."

    elif "python" in message:
        return "Python is a popular programming language for data science and web apps."

    elif "name" in message:
        return "I am a simple mock assistant built with Streamlit."

    elif "thank" in message:
        return "You're welcome!"

    else:
        return f"You said: {user_message}. This is a simulated local response, not an AI-generated answer."


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I am a mock assistant. Type a message to start chatting."
        }
    ]


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    with st.chat_message("user"):
        st.write(user_prompt)

    assistant_reply = generate_mock_reply(user_prompt)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    with st.chat_message("assistant"):
        st.write(assistant_reply)