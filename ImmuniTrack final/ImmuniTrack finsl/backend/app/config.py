import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env from backend directory, project directory, or workspace root (local dev only)
for env_path in [BASE_DIR / ".env", BASE_DIR.parent / ".env", BASE_DIR.parent.parent / ".env"]:
    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=False)

MONGO_URI = os.getenv("MONGODB_URL", os.getenv("MONGO_URI", ""))
MONGO_DB = os.getenv("MONGO_DB", "Vaccine")

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER", "")

DEFAULT_CORS_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
]

_env_cors = os.getenv("CORS_ORIGINS", "")
CORS_ORIGINS = (
    [origin.strip().rstrip("/") for origin in _env_cors.split(",") if origin.strip()]
    if _env_cors.strip()
    else DEFAULT_CORS_ORIGINS
)