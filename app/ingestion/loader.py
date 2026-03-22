import os
from langchain.document_loaders import PyPDFLoader, TextLoader

def load_documents(folder_path):
    documents = []

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if file.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())

        elif file.endswith(".txt") or file.endswith(".md"):
            loader = TextLoader(file_path)
            documents.extend(loader.load())

    return documents