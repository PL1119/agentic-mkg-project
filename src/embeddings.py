import json
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

from config import GRAPH_DIR, EMBEDDING_DIR
from llm_client import LLMClient


def extract_equation_texts(synthesized: dict):
    equations = []

    for entity in synthesized.get("entities", []):
        if entity.get("type") in ["Equation", "Model"]:
            equations.append(
                {
                    "name": entity["name"],
                    "text": entity.get("description", entity["name"]),
                }
            )

    return equations


def build_equation_embeddings(synthesized: dict, client: LLMClient | None = None):
    client = client or LLMClient()

    equations = extract_equation_texts(synthesized)

    if not equations:
        print("No equations found for embedding.")
        return []

    texts = [eq["text"] for eq in equations]
    vectors = client.embed_texts(texts)

    for eq, vec in zip(equations, vectors):
        eq["embedding"] = vec
        eq["norm"] = float(np.linalg.norm(vec))

    out_path = EMBEDDING_DIR / "equation_embeddings.json"
    out_path.write_text(json.dumps(equations, indent=2), encoding="utf-8")

    print(f"Saved equation embeddings: {out_path}")
    return equations


def build_similarity_edges(equations, threshold: float = 0.80):
    if not equations:
        return []

    vectors = np.array([eq["embedding"] for eq in equations])
    sim = cosine_similarity(vectors)

    edges = []

    for i in range(len(equations)):
        for j in range(i + 1, len(equations)):
            score = float(sim[i, j])
            if score >= threshold:
                edges.append(
                    {
                        "source": equations[i]["name"],
                        "target": equations[j]["name"],
                        "relation": "similar_to",
                        "similarity": score,
                        "source_norm": equations[i]["norm"],
                        "target_norm": equations[j]["norm"],
                    }
                )

    out_path = EMBEDDING_DIR / "equation_similarity_edges.csv"
    pd.DataFrame(edges).to_csv(out_path, index=False)

    print(f"Saved similarity edges: {out_path}")
    return edges
