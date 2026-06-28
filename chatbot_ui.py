import streamlit as st
from faq_chatbot import get_response

st.set_page_config(
    page_title="AI & ML Interview Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI & ML Interview Chatbot")

st.write("Ask any question from the FAQ database.")

user_question = st.text_input(
    "Enter your question:"
)

if user_question:

    response = get_response(
        user_question
    )

    st.success(response)