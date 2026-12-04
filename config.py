
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

DATABASE_PATH = BASE_DIR / "database" / "business.db"

DATA_PATH = BASE_DIR / "data" / "superstore.csv"

APP_NAME = "AI Business Analytics & Decision Support Agent"
