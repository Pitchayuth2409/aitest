from pathlib import Path

from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 🔹 Use a SMALL local embedding model (not a chat LLM)
Settings.embed_model = HuggingFaceEmbedding(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"
STORAGE_DIR = BASE_DIR / "storage"


def build_index():
    print(f"[RAG] Loading docs from: {DOCS_DIR}")
    documents = SimpleDirectoryReader(str(DOCS_DIR)).load_data()

    print("[RAG] Building vector index...")
    index = VectorStoreIndex.from_documents(documents)

    print(f"[RAG] Saving index to: {STORAGE_DIR}")
    index.storage_context.persist(persist_dir=str(STORAGE_DIR))

    print("[RAG] Done!")


if __name__ == "__main__":
    build_index()
