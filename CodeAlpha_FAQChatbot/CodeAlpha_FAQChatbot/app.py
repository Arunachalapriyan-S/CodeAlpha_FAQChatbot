import streamlit as st
from bot import FAQBot

st.set_page_config(page_title="Store FAQ Chatbot")
st.title("Store FAQ Chatbot")

bot = st.cache_resource(FAQBot)()
history = st.session_state.setdefault("history", [])
if question := st.chat_input("Ask about orders, delivery, returns or payment"):
    history += [("user", question), ("assistant", bot.answer(question))]
for role, message in history:
    st.chat_message(role).write(message)
