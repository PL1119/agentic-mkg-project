"""Prepare deterministic, self-contained paper packets for the Codex agents."""

import argparse
import json
from pathlib import Path

try:
    from .config import (
        CODEX_ANALYSIS_DIR,
        CODEX_EXTRACTION_DIR,
        CODEX_PACKET_DIR,
        PROJECT_ROOT,
        TEXT_DIR,
        CODEX_VERIFIED_DIR,
    )
except ImportError:  # Supports ``python src/prepare_codex_packets.py``.
    from config import CODEX_ANALYSIS_DIR, CODEX_EXTRACTION_DIR, CODEX_PACKET_DIR, CODEX_VERIFIED_DIR, PROJECT_ROOT, TEXT_DIR


SOURCE_CACHE = TEXT_DIR / "papers_text_and_images.json"


def portable_path(value: str) -> str:
    path = Path(value)
    try:
        return path.resolve().relative_to(PROJECT_ROOT.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def load_papers(refresh: bool = False) -> list[dict]:
    try:
        from .pdf_processing import process_all_papers
    except ImportError:
        from pdf_processing import process_all_papers
    if refresh or not SOURCE_CACHE.exists():
        return process_all_papers()
    return json.loads(SOURCE_CACHE.read_text(encoding="utf-8"))


def prepare_extractor_packets(refresh: bool = False) -> list[Path]:
    packets = []
    prompt_path = PROJECT_ROOT / "prompts" / "extractor_prompt.md"

    for paper in load_papers(refresh=refresh):
        paper_id = paper["paper_id"]
        packet = {
            "packet_version": "1.0",
            "agent": "extractor",
            "paper_id": paper_id,
            "file_name": paper["file_name"],
            "prompt_file": "prompts/extractor_prompt.md",
            "schema_file": "schemas/extraction.schema.json",
            "output_file": f"outputs/codex_extractions/{paper_id}_extraction.json",
            "instructions": (
                "Apply the extractor prompt to every supplied page. Read page images "
                "when text extraction is ambiguous, and write JSON only to output_file."
            ),
            "pages": [
                {
                    "page": page["page"],
                    "text": page["text"],
                    "image_path": portable_path(page["image_path"]),
                }
                for page in paper["pages"]
            ],
        }
        path = CODEX_PACKET_DIR / f"{paper_id}_extractor_packet.json"
        path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")
        packets.append(path)

    manifest = {
        "workflow_version": "1.0",
        "paper_count": len(packets),
        "extractor_prompt": prompt_path.relative_to(PROJECT_ROOT).as_posix(),
        "packets": [path.relative_to(PROJECT_ROOT).as_posix() for path in packets],
        "extraction_output_dir": CODEX_EXTRACTION_DIR.relative_to(PROJECT_ROOT).as_posix(),
    }
    manifest_path = CODEX_PACKET_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return packets


def prepare_verifier_packets() -> list[Path]:
    papers = {paper["paper_id"]: paper for paper in load_papers()}
    packets = []
    for extraction_path in sorted(CODEX_EXTRACTION_DIR.glob("*_extraction.json")):
        extraction = json.loads(extraction_path.read_text(encoding="utf-8"))
        paper_id = extraction.get("paper_id")
        if paper_id not in papers:
            raise ValueError(f"Unknown paper_id {paper_id!r} in {extraction_path}")
        paper = papers[paper_id]
        packet = {
            "packet_version": "1.0",
            "agent": "verifier",
            "paper_id": paper_id,
            "prompt_file": "prompts/verifier_agent.md",
            "schema_file": "schemas/verification.schema.json",
            "output_file": f"outputs/codex_verified/{paper_id}_verified.json",
            "instructions": (
                "Independently check the extraction against the supplied page text and images. "
                "Return the complete corrected extraction inside verified_extraction."
            ),
            "extraction": extraction,
            "pages": [
                {"page": page["page"], "text": page["text"], "image_path": portable_path(page["image_path"])}
                for page in paper["pages"]
            ],
        }
        path = CODEX_PACKET_DIR / f"{paper_id}_verifier_packet.json"
        path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")
        packets.append(path)
    return packets


def prepare_synthesizer_packet() -> Path:
    verified_paths = sorted(CODEX_VERIFIED_DIR.glob("*_verified.json"))
    if not verified_paths:
        raise FileNotFoundError(f"No verified artifacts found in {CODEX_VERIFIED_DIR}")
    analysis_path = CODEX_ANALYSIS_DIR / "connection_analysis.json"
    analysis = {}
    if analysis_path.exists():
        analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
    packet = {
        "packet_version": "1.0",
        "agent": "synthesizer",
        "prompt_file": "prompts/synthesizer_agent.md",
        "schema_file": "schemas/synthesized_mkg.schema.json",
        "output_file": "outputs/codex_synthesized/synthesized_mkg.json",
        "instructions": (
            "Merge only verified knowledge. Preserve provenance and build the explicit paper/section/"
            "equation hierarchy required by the schema. Use approved cross-paper connections from "
            "the analysis artifact only for flat triples."
        ),
        "verified_papers": [json.loads(path.read_text(encoding="utf-8")) for path in verified_paths],
        "connection_analysis": analysis,
    }
    path = CODEX_PACKET_DIR / "synthesizer_packet.json"
    path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def prepare_analysis_packet() -> Path:
    verified_paths = sorted(CODEX_VERIFIED_DIR.glob("*_verified.json"))
    if not verified_paths:
        raise FileNotFoundError(f"No verified artifacts found in {CODEX_VERIFIED_DIR}")
    packet = {
        "packet_version": "1.0",
        "agent": "analysis",
        "prompt_file": "prompts/connection_analysis_agent.md",
        "schema_file": "schemas/connection_analysis.schema.json",
        "output_file": "outputs/codex_analysis/connection_analysis.json",
        "instructions": (
            "Compare verified equations/models across different papers only and emit only strong, "
            "meaningful cross-paper connections."
        ),
        "verified_papers": [json.loads(path.read_text(encoding="utf-8")) for path in verified_paths],
    }
    path = CODEX_PACKET_DIR / "analysis_packet.json"
    path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["extractor", "verifier", "analysis", "synthesizer"], nargs="?", default="extractor")
    parser.add_argument("--refresh", action="store_true", help="Re-extract PDFs and page images")
    args = parser.parse_args()
    if args.stage == "extractor":
        packets = prepare_extractor_packets(refresh=args.refresh)
        print(f"Prepared {len(packets)} Codex extractor packets in {CODEX_PACKET_DIR}")
    elif args.stage == "verifier":
        packets = prepare_verifier_packets()
        print(f"Prepared {len(packets)} Codex verifier packets in {CODEX_PACKET_DIR}")
    elif args.stage == "analysis":
        path = prepare_analysis_packet()
        print(f"Prepared Codex analysis packet: {path}")
    else:
        path = prepare_synthesizer_packet()
        print(f"Prepared Codex synthesizer packet: {path}")


if __name__ == "__main__":
    main()
