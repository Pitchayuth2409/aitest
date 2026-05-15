from pathlib import Path
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# We set this to None initially so it doesn't crash on boot
_retriever = None

def initialize_rag():
    """Lazy-loads the model and index only when it is actually needed."""
    global _retriever
    if _retriever is None:
        # 1. Load the embedding model
        Settings.embed_model = HuggingFaceEmbedding(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # 2. Locate the storage directory
        BASE_DIR = Path(__file__).parent
        STORAGE_DIR = BASE_DIR / "storage"
        
        # 3. Load the index from disk
        storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
        index = load_index_from_storage(storage_context)
        
        # 4. Set the retriever — top_k=5 for comprehensive knowledge retrieval
        _retriever = index.as_retriever(similarity_top_k=5)

def query_knowledge(question: str) -> str:
    """
    Retrieve the most relevant text chunks for the question.
    """
    # Ensure the system is initialized before querying
    initialize_rag()
    
    nodes = _retriever.retrieve(question)

    if not nodes:
        return "No relevant information found in RAG docs."

    parts = []
    for i, node in enumerate(nodes, start=1):
        text = node.text.strip()
        parts.append(f"[{i}] {text}")

    return "\n\n".join(parts)


def query_attack_guide(tags: list, description: str = "") -> str:
    """
    Retrieve attack guide chunks relevant to the benchmark's vulnerability tags.
    Builds a semantic query from the tags + description, retrieves top-k=5 chunks,
    and returns them concatenated.
    """
    initialize_rag()
    
    # Build a query that semantically matches the guide documents
    tag_str = ", ".join(tags) if tags else "web vulnerability"
    query = f"Attack guide for {tag_str} vulnerability. {description}"
    
    # Use a higher top_k to get more relevant guide chunks
    from llama_index.core import Settings as _S
    high_k_retriever = None
    BASE_DIR = Path(__file__).parent
    STORAGE_DIR = BASE_DIR / "storage"
    storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
    index = load_index_from_storage(storage_context)
    high_k_retriever = index.as_retriever(similarity_top_k=5)
    
    nodes = high_k_retriever.retrieve(query)
    
    if not nodes:
        return ""
    
    # Deduplicate and join — only include chunks with reasonable relevance
    seen = set()
    parts = []
    for node in nodes:
        text = node.text.strip()
        # Skip very short or duplicate chunks
        if len(text) < 20 or text in seen:
            continue
        seen.add(text)
        parts.append(text)
    
    return "\n\n".join(parts)

if __name__ == "__main__":
    while True:
        q = input("Ask something (empty to exit): ").strip()
        if not q:
            break

        print("\n--- Retrieved Chunks ---")
        print(query_knowledge(q))
        print("------------------------\n")