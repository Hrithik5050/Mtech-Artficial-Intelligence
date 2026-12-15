
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]

load_dotenv(ROOT_DIR / ".env")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

DATA_DIR = ROOT_DIR / "data"
REPORT_DIR = DATA_DIR / "sample_reports"
CHROMA_DIR = ROOT_DIR / "chroma_db"

COLLECTION_NAME = "financial_documents"
