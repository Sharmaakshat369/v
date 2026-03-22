from langchain.embeddings import HuggingFaceEmbeddings

def get_embedding_model():
    # free + works well
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )