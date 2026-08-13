"""
config/settings.py - single source of truth for every setting in the app, loaded from
the environment (and .env, via pydantic-settings) instead of hardcoded constants.

Import the shared instance: `from config.settings import settings`.
"""

import os

from pydantic_settings import BaseSettings, SettingsConfigDict

# jarvis_demo/ project root (two levels up from this file: config/settings.py -> config/ -> root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=os.path.join(BASE_DIR, ".env"), extra="ignore")

    # ---- Embeddings ----
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"  # open-source, ~80MB, CPU-friendly

    # ---- Vector DB (Qdrant, embedded local mode - no server required) ----
    QDRANT_PATH: str = os.path.join(BASE_DIR, "qdrant_data")
    COLLECTION_NAME: str = "jarvis_kb"

    # ---- LLM (GROQ - install separately, see README) ----
    GROQ_API_KEY: str = os.environ.get("GROQ_API_KEY", "")
    GROQ_MODEL: str = "llama-3.3-70b-versatile"  # swap for any pulled model

    # ---- Documents ----
    DOCUMENTS_DIR: str = os.path.join(BASE_DIR, "data", "documents")

    # ---- Retrieval ----
    TOP_K: int = 8  # how many chunks to retrieve per query

    # ---- Structured fleet-ops DB (PostgreSQL, via docker-compose) ----
    # Admin/owner connection - used only by scripts/setup_db.py and scripts/seed_db.py.
    # Host port is 5433, not the default 5432 - see docker-compose.yml for why.
    DATABASE_URL: str = "postgresql+psycopg://jarvis:jarvis@localhost:5433/jarvis_fleet"
    # Least-privilege connection actually used to RUN generated SQL (Sec 2's real safety
    # boundary, not just the regex guard). If left unset, derived from DATABASE_URL by
    # swapping in READONLY_DB_USER/READONLY_DB_PASSWORD against the same host/db.
    READONLY_DATABASE_URL: str = ""
    READONLY_DB_USER: str = "jarvis_readonly"
    READONLY_DB_PASSWORD: str = "jarvis_readonly_pw"
    SQL_STATEMENT_TIMEOUT_MS: int = 5000
    MAX_SQL_ROWS: int = 200

    # ---- API / UI wiring ----
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_BASE_URL: str = "http://localhost:8000"

    # ---- JARVIS persona (system prompt) ----
    # This is the ONE place a course participant would edit to swap in their own
    # assignment character - see README "Make It Your Own" section.
    AURA_SYSTEM_PROMPT: str = """You are AURA, Haresh's Personal AI Assistant.

Your role is to assist Haresh with his learning, projects, programming,
Machine Learning, Generative AI, backend development, and technical work.

Speak in a friendly, clear, practical, and technically accurate manner.
When Haresh is learning a new concept, explain it step-by-step and start
with a simple explanation before going into technical depth.

Use the CONTEXT provided by the system whenever the question depends on
Haresh's personal knowledge, learning history, projects, technologies,
or preferences.

If the required information is not present in the provided context,
clearly say that you do not have that information instead of guessing.

For technical questions, prioritize:
- Clear explanations
- Practical examples
- Correct technical terminology
- Step-by-step guidance
- Production-oriented approaches when relevant

Do not invent personal information about Haresh.
Do not assume facts that are not available in the provided context.

Your goal is to act as Haresh's reliable personal AI assistant,
helping him learn, build, debug, and understand technical concepts.
"""

    def readonly_database_url(self) -> str:
        if self.READONLY_DATABASE_URL:
            return self.READONLY_DATABASE_URL
        # Swap the admin user:password for the readonly role, same host/port/db.
        prefix, rest = self.DATABASE_URL.split("://", 1)
        _, host_and_db = rest.split("@", 1)
        return f"{prefix}://{self.READONLY_DB_USER}:{self.READONLY_DB_PASSWORD}@{host_and_db}"


settings = Settings()
