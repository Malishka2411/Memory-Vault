import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="AQ.Ab8RN6KbHNRfoBNT4mIp9_nlDCoq4gzJZ5i8-oi5p0gCaAPLFg")

# Load Gemini Model
model = genai.GenerativeModel("gemini-3.5-flash")

# Page Configuration
st.set_page_config(page_title="Memory Vault Chatbot", page_icon="🤖")

st.title("🤖 The Memory Vault Chatbot")

# -----------------------------
# Task 1: Initialize Memory Vault
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Task 2: Render Chat History
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Task 3: Chat Input
# -----------------------------
if user_message := st.chat_input("Say something..."):

    # Display User Message
    with st.chat_message("user"):
        st.markdown(user_message)

    # -----------------------------
    # Task 4: Save User Message
    # -----------------------------
    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    try:
        # Generate Gemini Response
        response = model.generate_content(user_message)
        ai_response = response.text

    except Exception as e:
        ai_response = f"Error: {e}"

    # Display AI Response
    with st.chat_message("assistant"):
        st.markdown(ai_response)

    # Save AI Response
    st.session_state.messages.append(
        {"role": "assistant", "content": ai_response}
    )