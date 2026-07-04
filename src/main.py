from pdf_processing import process_all_papers
from llm_client import LLMClient
from agents.extractor_agent import run_extractor
from agents.verifier_agent import run_verifier
from agents.synthesizer_agent import run_synthesizer
from graph_builder import build_and_save_flat_graph
from tree_graph_builder import build_and_save_tree_graph
from visualization import visualize_graphs
from embeddings import build_equation_embeddings, build_similarity_edges


def main():
    print("\nSTEP 1: Processing PDFs")
    papers = process_all_papers()

    client = LLMClient()

    extractions = []
    verified_outputs = []

    print("\nSTEP 2: Agent 1 extraction")
    for paper in papers:
        extraction = run_extractor(paper, client=client)
        extractions.append(extraction)

    print("\nSTEP 3: Agent 2 verification")
    for paper, extraction in zip(papers, extractions):
        verified = run_verifier(paper["paper_id"], extraction, client=client)
        verified_outputs.append(verified)

    print("\nSTEP 4: Agent 3 synthesis")
    synthesized = run_synthesizer(verified_outputs, client=client)

    print("\nSTEP 5: Flat MKG")
    flat_G = build_and_save_flat_graph(synthesized)

    print("\nSTEP 6: Tree-style hierarchical MKG")
    tree_G = build_and_save_tree_graph(synthesized)

    print("\nSTEP 7: Visualizations")
    visualize_graphs(flat_G, tree_G)

    print("\nSTEP 8: Equation embeddings and vector similarity")
    equations = build_equation_embeddings(synthesized, client=client)
    build_similarity_edges(equations)

    print("\nPipeline complete.")


if __name__ == "__main__":
    main()
