from langchain.vectorstores import Chroma
from app.config import VECTOR_DB_PATH

def create_vector_store(chunks, embedding_model):
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=VECTOR_DB_PATH
    )
    vectordb.persist()  # saves to disk
    return vectordb