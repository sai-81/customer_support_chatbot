from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
import os
load_dotenv()
try:
    api_key = st.secrets["GROQ_API_KEY"] 
except Exception:
    api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(api_key=api_key, model="llama-3.3-70b-versatile",temperature=0.3, max_tokens=1024)
response = llm.invoke("say Hi")
print(response.content)