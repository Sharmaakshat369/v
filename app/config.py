import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# App settings
VECTOR_DB_PATH = "vector_db"

# Model settings
GEMINI_MODEL = "gemini-1.5-flash"

# Validation (optional but useful)
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")