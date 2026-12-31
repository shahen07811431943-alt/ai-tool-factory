from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

WORKSPACE_ROOT = Path(os.getenv("WORKSPACE_ROOT", "./workspace")).resolve()
APP_ENV = os.getenv("APP_ENV", "development")
MODEL_NAME = os.getenv("MODEL_NAME", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
