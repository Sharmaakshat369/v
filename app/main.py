from fastapi import FastAPI
from pydantic import BaseModel

# Ingestion
from app.ingestion.loader import load_documents
from app.ingestion.cleaner import clean_text

# RAG
from app.rag.chunker import chunk_documents
from app.rag.embedder import get_embedding_model
from app.rag.vector_store import create_vector_store
from app.rag.retriever import get_retriever

# Analysis
from app.analysis.multi_query import run_multi_query
from app.analysis.analyzer import generate_analysis

# Logic
from app.logic.contradiction import detect_contradictions
from app.logic.decision import make_decision

# Output
from app.output.report import generate_report

# Utils
from app.utils.helpers import combine_texts
from app.utils.logger import setup_logger, log_info

# Config
from app.config import VECTOR_DB_PATH

# Initialize app
app = FastAPI()
setup_logger()


# Request schema
class RequestData(BaseModel):
    folder_path: str


@app.get("/")
def home():
    return {"message": "VC Due Diligence AI is running 🚀"}


@app.post("/analyze-startup")
def analyze_startup(request: RequestData):
    try:
        log_info("Starting analysis pipeline...")

        # 1. Load + clean documents
        docs = load_documents(request.folder_path)
        clean_docs = clean_text(docs)
        log_info(f"Loaded {len(clean_docs)} documents")

        # 2. Chunking
        chunks = chunk_documents(clean_docs)

        # 3. Embeddings
        embedding_model = get_embedding_model()

        # 4. Vector DB
        vectordb = create_vector_store(chunks, embedding_model)

        # 5. Retriever
        retriever = get_retriever(vectordb)

        # 6. Multi-query (RAG retrieval)
        data = run_multi_query(retriever)

        # 7. Combine context
        context = combine_texts(data)

        # 8. LLM analysis (Gemini)
        analysis_text = generate_analysis(context)

        # 9. Logic layer
        contradictions = detect_contradictions(data.get("financial", ""))
        decision = make_decision(
            contradictions,
            data.get("risks", "")
        )

        # 10. Final report
        report = generate_report(
            analysis_text,
            contradictions,
            decision
        )

        log_info("Analysis completed successfully")

        return {
            "status": "success",
            "report": report
        }

    except Exception as e:
        log_info(f"Error: {str(e)}")
        return {
            "status": "error",
            "message": str(e)
        }