import os
import pathlib
import uuid
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from backend.ndee_client import EndeeClient
from backend.config import settings

load_dotenv(dotenv_path="../backend/.env")

DATA_DIR = pathlib.Path("../backend/data/seed")
CHUNK_SIZE = 180
CHUNK_OVERLAP = 40

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
ndee = EndeeClient()

def chunk_text(text: str):
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = words[i:i + CHUNK_SIZE]
        chunks.append(" ".join(chunk))
        i += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks

def main():
    #ndee.create_collection(settings.ndee_dimension)#

    vectors = []
    for filepath in DATA_DIR.glob("*.md"):
        title = filepath.stem.replace("_", " ").title()
        persona, _, stage = title.partition("-")
        stage = stage.strip().lower() or "general"
        persona = persona.strip().lower()
        text = filepath.read_text()
        for chunk in chunk_text(text):
            vector_id = str(uuid.uuid4())
            embedding = embedder.encode(chunk, normalize_embeddings=True).tolist()
            vectors.append({
                "id": vector_id,
                "vector": embedding,
                "metadata": {
                    "title": title,
                    "persona": persona,
                    "stage": stage,
                    "chunk": chunk
                }
            })

    batches = [vectors[i:i+100] for i in range(0, len(vectors), 100)]
    for batch in batches:
        ndee.upsert(batch)
    print(f"Ingested {len(vectors)} chunks into Endee collection '{settings.ndee_collection}'.")

if __name__ == "__main__":
    main()