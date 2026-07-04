# Agentic Mathematical Knowledge Graph Pipeline

This project builds a Mathematical Knowledge Graph (MKG) from scientific PDFs using a multi-agent architecture inspired by Cha-style MKG construction.

## Pipeline

PDF papers  
→ Agent 1: Extractor  
→ Agent 2: Verifier  
→ Agent 3: Synthesizer  
→ Flat MKG  
→ Tree-style hierarchical MKG  
→ Equation embeddings and vector similarity  

## Current Modes

### Mock mode

Runs without an API key:

```bash
LLM_PROVIDER=mock
