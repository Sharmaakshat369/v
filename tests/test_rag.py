from app.ingestion.loader import load_documents
from app.ingestion.cleaner import clean_text

from app.rag.chunker import chunk_documents
from app.rag.embedder import get_embedding_model
from app.rag.vector_store import create_vector_store
from app.rag.retriever import get_retriever


def test_rag_pipeline():
    folder_path = "data/startup_alpha"  # make sure this exists

    # Load + clean
    docs = load_documents(folder_path)
    clean_docs = clean_text(docs)

    assert len(clean_docs) > 0
    print("✅ Documents loaded")

    # Chunk
    chunks = chunk_documents(clean_docs)
    assert len(chunks) > 0
    print("✅ Chunking done")

    # Embed
    embedding_model = get_embedding_model()

    # Vector DB
    vectordb = create_vector_store(chunks, embedding_model)

    # Retriever
    retriever = get_retriever(vectordb)

    # Test query
    results = retriever.get_relevant_documents("What is the revenue?")

    assert len(results) > 0
    print("✅ RAG retrieval working")


if __name__ == "__main__":
    test_rag_pipeline()