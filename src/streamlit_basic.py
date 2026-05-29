import streamlit as st
import random
import time
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def get_ai_response(messages):
    response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.1,
    messages=messages
    )
    return response.choices[0].message.content

# Initialize chat history
# st.session_state.messages에 'messages'가 없으면 초기값을 
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Let's start chatting! 👇"}]

# Display chat messages from history on app rerun
# 대화 기록 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
# 사용자 입력 & AI 응답
if prompt := st.chat_input("What is up?"):
    if not api_key:
        st.info("Please add your OpenAI API key to continue")
        st.stop()

    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    response = get_ai_response(st.session_state.messages)
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response)
        
    st.session_state.messages.append({"role": "assistant", "content": response})
