from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent

# Gets the root project folder regardless of where the file is run from
VECTORSTORE_PATH = BASE_DIR / "notebook" / "data" / "vectorstore.faiss"
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.load_local(
    VECTORSTORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)
retriever=vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 3})