# Graph-RAG Design

This section designs a target retrieval architecture for engineering use, not a direct copy of G-Retriever.

## 1. Design Goals

- Retrieve equations/models plus applicability context.
- Filter by material and operating regime when possible.
- Prefer verified evidence over merely extracted claims.
- Preserve provenance and contradiction visibility.
- Control context size.
- Remain compatible with the current repository.

## 2. Target Retrieval Pipeline

1. Query decomposition
   - Detect target quantity or task.
   - Detect material names, operating conditions, units, regimes, implementation intent, and verification intent.

2. Candidate entity and equation retrieval
   - Lexical retrieval over names, symbols, descriptions, equations, evidence.
   - Semantic retrieval over equation/model summaries later.

3. Applicability filtering
   - Required materials
   - required initial/boundary conditions
   - validity and invalidity conditions
   - verification state

4. Connected-support retrieval
   - Pull evidence, quantities, conditions, and alternatives around top candidates.

5. Ranking
   - Relevance score
   - applicability match
   - verification score
   - evidence quality
   - contradiction penalty
   - graph-distance penalty

6. Context serialization
   - Structured answer context, not raw graph dump.

7. Final grounding
   - Answer generator can only cite records present in retrieval context.

## 3. Candidate Approaches

### A. Current retrieval with incremental improvements

Description:

- Keep NetworkX flat graph retrieval.
- Expand node text fields and structured filters.
- Add equation/applicability post-filtering before answer generation.

Benefits:

- Lowest risk.
- Fully compatible with current repo.
- No new retrieval infrastructure required.

Risks:

- Still largely lexical.
- Connected context remains shallow unless extended.

Dependency costs:

- Low.

Computational costs:

- Low to moderate.

Compatibility:

- Excellent.

Evaluation requirements:

- Relevance of retrieved equations for engineering queries.
- False-positive rate under material/regime mismatch.

### B. G-Retriever-inspired connected-subgraph retrieval

Description:

- Keep current graph artifacts but retrieve candidate nodes and then optimize a connected support subgraph instead of simple one-hop expansion.

Benefits:

- Better support bundles.
- More explainable than isolated node ranking.
- Directly addresses evidence connectivity.

Risks:

- More implementation complexity.
- Requires careful edge-cost/prize design for scientific graphs.

Dependency costs:

- Moderate.

Computational costs:

- Moderate.

Compatibility:

- Good if implemented as a post-ranking expansion layer over the existing graph.

Evaluation requirements:

- Subgraph usefulness vs noise.
- Context-size reduction vs support completeness.

### C. Hybrid graph plus vector retrieval

Description:

- Add semantic embeddings for equation/model records and evidence while retaining graph-based support expansion.

Benefits:

- Better synonym and paraphrase recall.
- More robust for user phrasing differences.

Risks:

- More infrastructure.
- Need embedding refresh/version management.

Dependency costs:

- Moderate to high.

Computational costs:

- Moderate.

Compatibility:

- Good if added as parallel index, not as a replacement.

Evaluation requirements:

- Recall improvement over lexical baseline.
- Provenance preservation and applicability precision.

## 4. Short-Term Recommendation

Recommend:

- Approach A plus a narrow slice of B.

Specifically:

1. Keep current flat-graph TF-IDF retrieval.
2. Introduce parallel engineering knowledge records offline.
3. Rank equation/model records, not generic nodes, when enough structured records exist.
4. Add deterministic applicability filtering and verification scoring.
5. Expand each top candidate into a bounded connected support bundle:
   - inputs
   - outputs
   - assumptions
   - conditions
   - evidence
   - alternatives

Why this is safest:

- Preserves existing retrieval behavior as baseline.
- Adds high-information structure before adding heavier dependencies.
- Avoids premature full G-Retriever imitation.

## 5. Longer-Term Research Direction

Recommend:

- Approach C with a B-style connected-subgraph selection layer.

Longer-term target:

- Hybrid lexical plus embedding retrieval over equation/model records and evidence.
- Connected support-graph assembly.
- Optional learned reranker after enough verified training/evaluation data exists.

## 6. Ranking Features For Target System

Suggested ranking formula components:

- `lexical_score`
- `semantic_score`
- `target_quantity_match`
- `material_match`
- `operating_regime_match`
- `verification_score`
- `evidence_quality_score`
- `contradiction_penalty`
- `graph_distance_penalty`
- `source_diversity_bonus`

## 7. Context Serialization Format

Recommended answer context object:

```json
{
  "request_id": "string",
  "target_task": "string",
  "candidate_records": [],
  "support_bundle": {
    "equations": [],
    "quantities": [],
    "conditions": [],
    "evidence": [],
    "alternatives": [],
    "verification": []
  },
  "warnings": [],
  "excluded_candidates": []
}
```

## 8. Contradiction Handling

- Never hide contradictory records.
- Surface:
  - selected record
  - competing records
  - why one ranked higher
  - whether the issue is unresolved

## 9. Final Grounding Policy

- Final answer may cite only retrieved support records.
- If applicability evidence is missing, answer must say so.
- If units or conditions are missing, answer must say so.
