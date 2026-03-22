from fastapi import APIRouter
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
from app.utils.logger import log_info

router = APIRouter()


# Request schema
class RequestData(BaseModel):
    folder_path: str


@router.get("/")
def home():
    return {"message": "VC Due Diligence AI is running 🚀"}


@router.post("/analyze-startup")
def analyze_startup(request: RequestData):
    try:
        log_info("Starting analysis pipeline...")

        # 1. Load + clean
        docs = load_documents(request.folder_path)
        clean_docs = clean_text(docs)

        # 2. Chunk
        chunks = chunk_documents(clean_docs)

        # 3. Embed
        embedding_model = get_embedding_model()

        # 4. Vector DB
        vectordb = create_vector_store(chunks, embedding_model)

        # 5. Retriever
        retriever = get_retriever(vectordb)

        # 6. Multi-query
        data = run_multi_query(retriever)

        # 7. Context
        context = combine_texts(data)

        # 8. LLM analysis
        analysis_text = generate_analysis(context)

        # 9. Logic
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