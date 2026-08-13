"""
src/db/seed_data.py - seed data for AURA's structured learning database.
"""

LEARNING_PROGRESS = [
    {
        "topic": "Machine Learning",
        "category": "ML",
        "status": "learning",
        "progress": 80,
        "notes": "Working on model training, evaluation, feature selection, and time series.",
    },
    {
        "topic": "Generative AI",
        "category": "GenAI",
        "status": "learning",
        "progress": 85,
        "notes": "Learning LLMs, prompting, embeddings, RAG, chunking, reranking, and retrieval.",
    },
    {
        "topic": "RAG",
        "category": "GenAI",
        "status": "completed",
        "progress": 100,
        "notes": "Implemented personal RAG pipeline using Qdrant and Groq.",
    },
    {
        "topic": "Agentic AI",
        "category": "GenAI",
        "status": "learning",
        "progress": 70,
        "notes": "Learning agents, tools, planning, execution, memory, and workflows.",
    },
    {
        "topic": "FastAPI",
        "category": "Backend",
        "status": "learning",
        "progress": 80,
        "notes": "Working with APIs, services, repositories, SQLAlchemy, PostgreSQL, and testing.",
    },
    {
        "topic": "MLOps",
        "category": "ML",
        "status": "learning",
        "progress": 50,
        "notes": "Learning deployment, pipelines, monitoring, and production ML workflows.",
    },
]