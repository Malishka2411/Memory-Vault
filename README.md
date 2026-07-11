# 🤖 Memory Vault Chatbot

## Overview

The Memory Vault Chatbot is a Streamlit-based conversational AI application powered by Google's Gemini API. Unlike a stateless chatbot, this application uses Streamlit's Session State to maintain conversation history, allowing the chatbot to remember previous messages throughout the session.

This project was developed as part of the **MirAI School of Technology – Virtual Summer Internship 2026 (AI Builder Track)**.

---

## Features

* Interactive chat interface using `st.chat_input()`
* Persistent conversation history using `st.session_state`
* Real-time AI responses powered by Gemini
* User and assistant messages displayed in a chat-style layout
* Chat history remains visible even when the app reruns
* Simple and user-friendly interface

---

## Technologies Used

* Python
* Streamlit
* Google Generative AI (Gemini API)

---

## Project Structure

```text
Memory Vault/
│
├── app.py
├── README.md
└── requirements.txt
```

---

## Installation

### 1. Clone or Download the Project

Place the project folder on your system.

### 2. Install Dependencies

```bash
pip install streamlit google-generativeai
```

### 3. Configure Gemini API Key

Open `app.py` and replace:

```python
genai.configure(api_key="YOUR_API_KEY")
```

with your actual Gemini API key.

---

## Running the Application

Open a terminal inside the project folder and run:

```bash
streamlit run app.py
```

The application will launch automatically in your default web browser.

---

## How It Works

### Memory Initialization

The chatbot creates a memory vault using Streamlit Session State:

```python
if "messages" not in st.session_state:
    st.session_state.messages = []
```

### Rendering Chat History

All previous messages are displayed whenever the app reruns:

```python
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
```

### Chat Input

Users enter messages through Streamlit's chat interface:

```python
if user_message := st.chat_input("Say something..."):
```

### Storing Messages

Both user messages and AI responses are stored in session memory:

```python
st.session_state.messages.append(
    {"role": "user", "content": user_message}
)
```

```python
st.session_state.messages.append(
    {"role": "assistant", "content": ai_response}
)
```

---

## Screenshots

### Initial Chat

![Initial Chat](screenshots/chat.png)

## Example Conversation

**User:** Hello

**Assistant:** Hi! How can I help you today?

**User:** What did I just say?

**Assistant:** You said "Hello".

**User:** Tell me a joke.

**Assistant:** Why do programmers prefer dark mode? Because light attracts bugs!

---

## Learning Outcomes

Through this project, the following concepts were learned:

* Stateful web applications
* Streamlit Session State
* Chat-based user interfaces
* Gemini API integration
* Persistent conversation management
* Interactive AI application development

---

## Author

**Malishka Paul**
B.Tech CSE (AI & ML)
Guru Tegh Bahadur Fourth Centenary Engineering College (GTB4CEC)

---

## Internship

MirAI School of Technology
Virtual Summer Internship 2026 – AI Builder Track
