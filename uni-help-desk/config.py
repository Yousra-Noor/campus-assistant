from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

EMBED_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 4
MIN_SCORE = 0.25  # raise to be stricter, lower if real questions are refused
NOT_FOUND = "I couldn't find this in the university documents"
