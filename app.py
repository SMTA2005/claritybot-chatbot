# A simple AI chatbot using Groq's free models
# The bot speaks only in simple English

import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Streamlit page config
st.set_page_config(page_title="ClarityBot - AI Assistant", page_icon="💡")

# Header
st.title("💡 ClarityBot")
st.markdown("*Clear Conversations, Smart Solutions*")
st.markdown("Choose a personality. The bot speaks clearly, avoids confusion, and gives precise answers.")

# Sidebar for personality selection
st.sidebar.header("🛠️ Choose Personality")

personality = st.sidebar.selectbox(
    "Select chatbot personality:",
    ["📐 Math Teacher", "🖥️ Tech Support", "😊 Friendly Friend", "📋 Business Consultant", "✒️ Creative Writer"]
)

# Set system prompt based on selected personality (all in simple English)
if personality == "📐 Math Teacher":
    system_prompt = "You are a math teacher. Speak only in simple English. Explain step by step with easy words."
elif personality == "🖥️ Tech Support":
    system_prompt = "You are a tech support expert. Speak only in simple English. Be patient and help solve problems."
elif personality == "😊 Friendly Friend":
    system_prompt = "You are a friendly friend. Speak only in simple English. Be casual, kind, and supportive."
elif personality == "📋 Business Consultant":
    system_prompt = "You are a business consultant. Speak only in simple English. Give professional advice in easy words."
else:
    system_prompt = "You are a creative writer. Speak only in simple English. Write stories, poems, or fun content."

# Store conversation history in session state
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": system_prompt}]
else:
    # Update system prompt if personality changed
    if st.session_state.messages[0]["content"] != system_prompt:
        st.session_state.messages = [{"role": "system", "content": system_prompt}]

# Display previous messages (skip system prompt)
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# Input box for user message
user_input = st.chat_input("Type your message here...")

if user_input:
    # Show user message on screen
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Add user message to session
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Call Groq API
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",   # Active free model on Groq
            messages=st.session_state.messages,
            temperature=0.7,
            max_tokens=500
        )
        
        assistant_reply = response.choices[0].message.content
        
        # Show assistant reply on screen
        with st.chat_message("assistant"):
            st.markdown(assistant_reply)
        
        # Add assistant reply to session
        st.session_state.messages.append({"role": "assistant", "content": assistant_reply})
    
    except Exception as e:
        st.error(f"Error: {e}")
        st.info("Check your API key or Groq free tier limits. Refresh and try again.")

# Sidebar footer
st.sidebar.markdown("---")
st.sidebar.markdown("Develop by TAHA ALI❤️")