from pathlib import Path
import os

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv():
        return False

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PAPERS_DIR = PROJECT_ROOT / "papers"
PROMPTS_DIR = PROJECT_ROOT / "prompts"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

TEXT_DIR = OUTPUTS_DIR / "texts"
IMAGE_DIR = OUTPUTS_DIR / "page_images"
EXTRACTION_DIR = OUTPUTS_DIR / "extractions"
VERIFIED_DIR = OUTPUTS_DIR / "verified"
EMBEDDING_DIR = OUTPUTS_DIR / "embeddings"
ANSWER_DIR = OUTPUTS_DIR / "answers"
CODEX_PACKET_DIR = OUTPUTS_DIR / "codex_packets"
CODEX_PACKET_PAGE_DIR = CODEX_PACKET_DIR / "page_mode"
CODEX_PACKET_MATH_DIR = CODEX_PACKET_DIR / "math_mode"
CODEX_EXTRACTION_DIR = OUTPUTS_DIR / "codex_extractions"
CODEX_EXTRACTION_PAGE_DIR = CODEX_EXTRACTION_DIR / "page_mode"
CODEX_EXTRACTION_MATH_DIR = CODEX_EXTRACTION_DIR / "math_mode"
CODEX_VERIFIED_DIR = OUTPUTS_DIR / "codex_verified"
CODEX_ANALYSIS_DIR = OUTPUTS_DIR / "codex_analysis"
CODEX_SYNTHESIZED_DIR = OUTPUTS_DIR / "codex_synthesized"
CODEX_GRAPH_DIR = CODEX_SYNTHESIZED_DIR / "graphs"
MATH_CHUNK_DIR = OUTPUTS_DIR / "math_chunks"
GRAPH_DIR = CODEX_GRAPH_DIR

for folder in [
    PAPERS_DIR,
    PROMPTS_DIR,
    OUTPUTS_DIR,
    TEXT_DIR,
    IMAGE_DIR,
    EXTRACTION_DIR,
    VERIFIED_DIR,
    EMBEDDING_DIR,
    ANSWER_DIR,
    CODEX_PACKET_DIR,
    CODEX_PACKET_PAGE_DIR,
    CODEX_PACKET_MATH_DIR,
    CODEX_EXTRACTION_DIR,
    CODEX_EXTRACTION_PAGE_DIR,
    CODEX_EXTRACTION_MATH_DIR,
    CODEX_VERIFIED_DIR,
    CODEX_ANALYSIS_DIR,
    CODEX_SYNTHESIZED_DIR,
    CODEX_GRAPH_DIR,
    MATH_CHUNK_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").lower()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

PAGE_IMAGE_DPI = int(os.getenv("PAGE_IMAGE_DPI", "150"))
MAX_PAGES_PER_PAPER = os.getenv("MAX_PAGES_PER_PAPER", "")

if MAX_PAGES_PER_PAPER.strip():
    MAX_PAGES_PER_PAPER = int(MAX_PAGES_PER_PAPER)
else:
    MAX_PAGES_PER_PAPER = None
