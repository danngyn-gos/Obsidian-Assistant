import streamlit as st
from backend.retrieve_agent import run_llm
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Dan's Obsidian AI Assistant", page_icon="📚", layout="wide")

st.title("📚 Obsidian Vault Chatbot")

# Initialize session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_query = st.text_input(
    "Ask a question", placeholder="Explain my Markov Chain notes..."
)

if st.button("Send") and user_query.strip() != "":
    # Run your LLM retrieval chain
    response = run_llm(user_query, st.session_state.chat_history)

    # Store in chat history
    st.session_state.chat_history.append(("user", user_query))
    st.session_state.chat_history.append(("assistant", response["answer"]))
    # st.session_state.chat_history.append(("assistant", response["source_documents"]))

# Clear chat history
if st.button("Clear Conversation"):
    st.session_state.chat_history = []
    st.rerun()

# Display in reverse, but keep user -> assistant pairs grouped
history = st.session_state.chat_history

# Iterate in reverse steps of 2 (user, assistant)
for i in range(len(history) - 2, -1, -2):
    user_role, user_msg = history[i]
    assistant_role, assistant_msg = history[i + 1]

    # Display converstaion history
    st.markdown(f"**🧑 You:** {user_msg}")
    st.markdown(f"**🤖 Assistant:** {assistant_msg}")

    st.divider()
