from pathlib import Path
import re
from typing import List

from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

from llm_client import call_llm  # our Llama connector


# ---------- Embeddings (same as build_index/query) ---------- #

# Use the same small local embedding model
Settings.embed_model = HuggingFaceEmbedding(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

BASE_DIR = Path(__file__).parent
STORAGE_DIR = BASE_DIR / "storage"

# Load the existing RAG index from disk
storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
index = load_index_from_storage(storage_context)

# Retriever: only does vector search (no LLM)
retriever = index.as_retriever(similarity_top_k=3)


# ---------- Port → service mapping + helper ---------- #

PORT_SERVICE_MAP = {
    "22": ["ssh", "secure shell"],
    "80": ["http", "web server", "website"],
    "443": ["https", "tls", "ssl", "secure web"],
    # add more later if you want:
    # "21": ["ftp", "file transfer protocol"],
    # "3306": ["mysql", "database"],
}


def expand_question_with_services(question: str) -> str:
    """
    Detect port numbers in the question (e.g., 'port 22')
    and expand with related service keywords to help retrieval.
    """
    ports = re.findall(r"\b(?:port\s*)?(\d{1,5})\b", question.lower())
    extra_terms: List[str] = []

    for p in ports:
        if p in PORT_SERVICE_MAP:
            extra_terms.extend(PORT_SERVICE_MAP[p])

    if extra_terms:
        expanded = question + "\n\nRelated services/keywords: " + ", ".join(extra_terms)
        return expanded

    return question


# ---------- Core: RAG + Llama combined ---------- #

def answer_with_llama(question: str) -> str:
    """
    1) Use RAG to fetch relevant chunks from your docs
    2) Send them + question to Llama (via llm_client.call_llm)
    3) Get a structured, defensive-only VA answer
    """
    # 1) Expand question using port → service hints
    expanded_question = expand_question_with_services(question)

    # 2) Retrieve relevant nodes from RAG index
    nodes = retriever.retrieve(expanded_question)

    if not nodes:
        context_text = "No relevant internal knowledge was found."
    else:
        chunks = []
        for i, node in enumerate(nodes, start=1):
            src = node.metadata.get("file_name", "unknown source")
            text = node.text.strip()
            chunks.append(f"[{i}] (source: {src})\n{text}")
        context_text = "\n\n".join(chunks)

    # 3) Build prompt for Llama 3.1
    system_prompt = (
        "You are a cybersecurity vulnerability assessment assistant. "
        "You ONLY provide defensive analysis and mitigation advice. "
        "You must NOT generate exploit payloads, attack code, or step-by-step "
        "attack instructions. Focus on explaining risks and how to harden systems."
    )

    user_prompt = f"""
Question:
{question}

Relevant internal knowledge (from RAG):
{context_text}

Using ONLY the information above and your general security knowledge, answer:

1. Short summary (2–3 sentences).
2. Key risks (bullet points).
3. Recommended defensive actions (bullet points, concrete and practical).

Do NOT generate exploit payloads or step-by-step attack instructions.
Keep the answer structured and clear.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    # 4) Call Llama via Ollama
    answer = call_llm(messages)
    return answer


if __name__ == "__main__":
    # Small CLI tester
    print("RAG + Llama 3.1 VA assistant. Empty question to exit.\n")
    while True:
        q = input("Question: ").strip()
        if not q:
            break

        print("\n--- Llama RAG Answer ---")
        try:
            resp = answer_with_llama(q)
            print(resp)
        except Exception as e:
            print(f"[ERROR] {e}")
        print("------------------------\n")
