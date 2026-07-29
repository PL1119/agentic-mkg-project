"""Deterministic lexical retrieval over engineering candidates."""

from __future__ import annotations

from dataclasses import dataclass, field

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .constants import LEXICAL_FIELD_WEIGHTS
from .indexing import EngineeringRetrievalIndex


@dataclass(slots=True)
class LexicalFieldIndex:
    vectorizer: TfidfVectorizer
    matrix: object
    candidate_ids: list[str]


@dataclass(slots=True)
class EngineeringLexicalIndex:
    field_indexes: dict[str, LexicalFieldIndex] = field(default_factory=dict)


def build_lexical_index(index: EngineeringRetrievalIndex) -> EngineeringLexicalIndex:
    field_indexes: dict[str, LexicalFieldIndex] = {}
    candidate_ids = [candidate.candidate_node_id for candidate in index.candidates]
    for field_name in LEXICAL_FIELD_WEIGHTS:
        documents = [candidate.field_texts.get(field_name, "") or " " for candidate in index.candidates]
        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        if not documents:
            matrix = None
        else:
            try:
                matrix = vectorizer.fit_transform(documents)
            except ValueError:
                matrix = None
        field_indexes[field_name] = LexicalFieldIndex(vectorizer=vectorizer, matrix=matrix, candidate_ids=candidate_ids)
    return EngineeringLexicalIndex(field_indexes=field_indexes)


def score_lexical_relevance(query_text: str, lexical_index: EngineeringLexicalIndex) -> dict[str, dict[str, float]]:
    results: dict[str, dict[str, float]] = {}
    for field_name, field_index in lexical_index.field_indexes.items():
        if field_index.matrix is None:
            continue
        query_vector = field_index.vectorizer.transform([query_text])
        similarities = cosine_similarity(query_vector, field_index.matrix).ravel()
        for node_id, score in zip(field_index.candidate_ids, similarities, strict=False):
            results.setdefault(node_id, {})[field_name] = float(score)
    return results
