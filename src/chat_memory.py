from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from llm import llm
from retriever import retriever

chat_history=[]
def format_context(docs):
    return "\n\n".join([doc.page_content for doc in docs])
prompt=ChatPromptTemplate.from_messages([
    ("system","""You are a helpful customer support assistant. Use the following retrieved documents to answer the question politely and concisely. If you don't know the answer, say ,: 'I don't have the information . Please contact support.'
    "Context: {context}"""),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human","{question}")
])
rag_chain={
    "context":retriever|format_context,
    "question":RunnablePassthrough(),
    "chat_history": lambda x: chat_history
} |prompt |llm|StrOutputParser()
def chat(query):
    response=rag_chain.invoke(query)
    chat_history.append(HumanMessage(content=query))
    chat_history.append(AIMessage(content=response))
    if len(chat_history)>10:
        chat_history.pop(0)
        chat_history.pop(0)
    return response
def reset_memory():
    chat_history.clear()
    return "Chat history cleared."
if __name__ == "__main__":
    queries = [
        "How do I cancel my order?",
        "What is your refund policy?",
        "How do I reset my password?",
        "Do you offer free shipping?",   # test fallback
    ]
    for q in queries:
        print(f"\n🙋 {q}")
        print(f"🤖 {chat(q)}")






