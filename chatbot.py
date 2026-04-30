import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import time

# Load env
load_dotenv()

# Page config
st.set_page_config(
    page_title="ChatBot",
    page_icon="🤖",
    layout="centered",
)

st.title("Generative AI ChatBot")

# Session state
if "messages_history" not in st.session_state:
    st.session_state.messages_history = []

# Show history
for message in st.session_state.messages_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3
)

# Input
user_prompt = st.chat_input("Ask ChatBot...")


# typingEffect
def typing_effect(text):
    placeholder = st.empty()   # UI container
    output = ""

    for char in text:
        output += char
        placeholder.markdown(output)   # ✅ updates UI
        time.sleep(0.03)

if user_prompt:
    # Show user message
    st.chat_message("user").markdown(user_prompt)

    # Save user message
    st.session_state.messages_history.append({
        "role": "user",
        "content": user_prompt
    })

   # messages 
    messages = [{"role": "system", "content": "You are a helpful assistant."}] \
        + st.session_state.messages_history

    # LLM response
    response = llm.invoke(messages)

    assistant_response = response.content

    # Save assistant message
    st.session_state.messages_history.append({
        "role": "assistant",
        "content": assistant_response
    })

    # Show assistant message
    with st.chat_message("assistant"):
        typing_effect(assistant_response)