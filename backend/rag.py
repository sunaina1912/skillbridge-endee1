from typing import List, Dict
from sentence_transformers import SentenceTransformer
from openai import OpenAI
from .config import settings
from .ndee_client import EndeeClient

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
llm = OpenAI(api_key=settings.openai_api_key)
ndee = EndeeClient()

def embed_text(text: str) -> List[float]:
    return embedder.encode(text, normalize_embeddings=True).tolist()

def search_context(question: str, persona: str) -> List[Dict]:
    embedding = embed_text(question)
    filters = {"persona": persona} if persona != "general" else {}
    matches = ndee.search(embedding, filters, settings.top_k)
    return matches

def build_prompt(question: str, matches: List[Dict]) -> str:
    context_blocks = "\n\n".join(
        f"[Source: {m['metadata'].get('title','unknown')}]\n{m['metadata'].get('chunk','')}"
        for m in matches
    )
    return (
        "You are SkillBridge, a career mentor.\n"
        "Use ONLY the context below. Cite the source titles when possible.\n\n"
        f"Context:\n{context_blocks}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )

def answer_question(question: str, persona: str) -> Dict:
    matches = search_context(question, persona)
    context_blocks = "\n\n".join(
        f"[Source: {m['metadata'].get('title','unknown')}]\n{m['metadata'].get('chunk','')}"
        for m in matches
    )
    prompt = (
        "You are SkillBridge, a career mentor.\n"
        "Use ONLY the context below. Cite the source titles when possible.\n\n"
        f"Context:\n{context_blocks}\n\n"
        f"Question: {question}\n\n"
        "Answer:"
    )

    completion = llm.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.15,
    )
    answer = completion.choices[0].message.content.strip()

    return {
        "answer": answer,
        "sources": [
            {
                "title": m["metadata"].get("title"),
                "persona": m["metadata"].get("persona"),
                "stage": m["metadata"].get("stage"),
                "score": m.get("score"),
                "chunk": m["metadata"].get("chunk"),
            }
            for m in matches
        ],
    }