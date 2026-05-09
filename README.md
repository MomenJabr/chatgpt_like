# chatgpt_like
A simple ChatGPT-like chat app built with Python and Streamlit, using local mock responses without any external LLM or API.
# ChatGPT-like Streamlit App

A simple ChatGPT-like chat application built with Python and Streamlit.

This project creates a basic chat interface where the user can type messages and receive mock assistant replies. The app does not use ChatGPT, any external LLM, or any API. All responses are generated locally using a simple Python function.

## Features

- Chat-style interface using Streamlit
- User input using `st.chat_input`
- Messages displayed using `st.chat_message`
- Conversation history stored in `st.session_state.messages`
- Local mock assistant replies
- No external AI model or API integration

## Technologies Used

- Python
- Streamlit
- Streamlit chat components
- Session state management
- Basic Python functions
- Conditional logic

## How to Run

Install Streamlit:

```bash
pip install streamlit
