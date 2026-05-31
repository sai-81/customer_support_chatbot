from llm import llm
from retriever import retriever
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
prompt=ChatPromptTemplate.from_messages([
    ("system","""You are a helpful customer support assistant. Use the following retrieved documents to answer the question politely and concisely. If you don't know the answer, say ,: 'I don't have the information . Please contact support.'
    "Context: {context}"""),
    ("human","{question}")
])
def format_context(docs):
    return "\n\n".join([doc.page_content for doc in docs])
rag_chain={
    "context": retriever | format_context,
    "question": RunnablePassthrough()
}|prompt|llm|StrOutputParser()

def ask(query):
    response= rag_chain.invoke(query)
    return response

if __name__ == "__main__":
    queries = [
        "How do I cancel my order?",
        "What is your refund policy?",
        "How do I reset my password?",
        "Do you offer free shipping?",   # test fallback
    ]
    for q in queries:
        print(f"\n🙋 {q}")
        print(f"🤖 {ask(q)}")
