"""
HealthMate Chatbot view.
"""

import streamlit as st
from controllers.chatboat_controller import process_chat
from models.chatbot_model import get_chat_history

def chatbot_view():
    st.title(" HealthMate Chatbot")

    if not st.session_state.get("logged_in"):
        st.warning("Please log in to use the chatbot.")
        return

    st.markdown("Ask me anything about your health symptoms or concerns.")

    user_input = st.text_input("Your message")
    if st.button("Send"):
        if user_input:
            response = process_chat(st.session_state["user_id"], user_input)
            st.success(f"Bot: {response}")
        else:
            st.error("Please enter a message.")

    st.markdown("---")
    st.subheader(" Chat History")

    history = get_chat_history(st.session_state["user_id"])
    for chat in history[:10]:
        st.write(f" You: {chat['message']}")
        st.write(f" Bot: {chat['response']}")
