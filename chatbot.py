import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("API Key not found in `.env`. Please add GEMINI_API_KEY=your_key_here")
    st.stop()

# Configure Gemini API
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

# Page config
st.set_page_config(page_title="Chatbot", page_icon="💬", layout="centered")

# Dark mode CSS
st.markdown("""
    <style>
    body {
        background-color: #0E1117;
        color: #FFFFFF;
    }
    .chat-container {
        display: flex;
        flex-direction: column;
    }
    .chat-bubble-user {
        background-color: #4CAF50;
        color: white;
        border-radius: 12px;
        padding: 10px;
        margin: 5px 0;
        width: fit-content;
        max-width: 80%;
        align-self: flex-end;
        font-size: 16px;
    }
    .chat-bubble-bot {
        background-color: #262730;
        color: white;
        border-radius: 12px;
        padding: 10px;
        margin: 5px 0;
        width: fit-content;
        max-width: 80%;
        align-self: flex-start;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("💬AI Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "text": user_input})
    try:
        response = model.generate_content(user_input)
        bot_reply = response.text
    except Exception as e:
        bot_reply = f"⚠️ Error: {e}"
    st.session_state.messages.append({"role": "bot", "text": bot_reply})

# Display messages
chat_html = '<div class="chat-container">'
for msg in st.session_state.messages:
    if msg["role"] == "user":
        chat_html += f'<div class="chat-bubble-user">{msg["text"]}</div>'
    else:
        chat_html += f'<div class="chat-bubble-bot">{msg["text"]}</div>'
chat_html += '</div>'

st.markdown(chat_html, unsafe_allow_html=True)
