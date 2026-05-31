import streamlit as st
from retriever import retriever
from llm import llm
from rag_chain import rag_chain
from chat_memory import chat,reset_memory
st.set_page_config(page_title="Support AI ",page_icon="🤖",layout="centered")

if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]
with st.sidebar:
    st.title("🤖 SupportAI")
    st.markdown("I can help you with:")
    st.markdown("""
    - 📦 Orders & cancellations
    - 💳 Payments & refunds
    - 🔐 Account & password
    - 🚚 Shipping & delivery
    """)
    st.divider()
    if st.button("🗑️ Clear Conversation"):
        reset_memory()
        st.session_state.chat_history=[]
        st.rerun()
st.title("🤖 Customer Support Chatbot")
st.caption("Ask me anything about your orders, payments, or account.")
st.divider()
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
if user_input := st.chat_input("Type your question here..."):
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat(user_input)
        st.write(response)
    st.session_state.chat_history.append({"role": "assistant", "content": response})



