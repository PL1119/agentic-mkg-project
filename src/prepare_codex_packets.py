"""Prepare deterministic, self-contained paper packets for the Codex agents."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import median

try:
    from .config import (
        CODEX_ANALYSIS_DIR,
        CODEX_EXTRACTION_DIR,
        CODEX_PACKET_DIR,
        CODEX_PACKET_MATH_DIR,
        CODEX_PACKET_PAGE_DIR,
        CODEX_VERIFIED_DIR,
        MATH_CHUNK_DIR,
        PROJECT_ROOT,
        TEXT_DIR,
    )
except ImportError:  # Supports ``python src/prepare_codex_packets.py``.
    from config import (
        CODEX_ANALYSIS_DIR,
        CODEX_EXTRACTION_DIR,
        CODEX_PACKET_DIR,
        CODEX_PACKET_MATH_DIR,
        CODEX_PACKET_PAGE_DIR,
        CODEX_VERIFIED_DIR,
        MATH_CHUNK_DIR,
        PROJECT_ROOT,
        TEXT_DIR,
    )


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


def extractor_output_file(paper_id: str, chunking_mode: str) -> str:
    if chunking_mode == "page":
        return f"outputs/codex_extractions/{paper_id}_extraction.json"
    return f"outputs/codex_extractions/math_mode/{paper_id}_extraction.json"


def load_math_chunk_manifest(chunk_dir: Path = MATH_CHUNK_DIR) -> dict:
    manifest_path = chunk_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Math chunk manifest not found: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest.get("artifacts"), list):
        raise ValueError(f"Invalid math chunk manifest at {manifest_path}")
    return manifest


def load_math_chunk_artifacts(chunk_dir: Path = MATH_CHUNK_DIR) -> dict[str, dict]:
    manifest = load_math_chunk_manifest(chunk_dir=chunk_dir)
    artifacts = {}
    for artifact_ref in manifest["artifacts"]:
        artifact_path = PROJECT_ROOT / artifact_ref
        if not artifact_path.exists():
            raise FileNotFoundError(f"Math chunk artifact listed in manifest is missing: {artifact_path}")
        artifact = json.loads(artifact_path.read_text(encoding="utf-8"))
        paper_id = artifact.get("paper_id")
        if not paper_id:
            raise ValueError(f"Chunk artifact missing paper_id: {artifact_path}")
        artifacts[paper_id] = artifact
    return artifacts


def build_page_mode_pages(paper: dict) -> list[dict]:
    return [
        {
            "page": page["page"],
            "text": page["text"],
            "image_path": portable_path(page["image_path"]),
        }
        for page in paper["pages"]
    ]


def validate_chunk_record(chunk: dict) -> list[str]:
    errors = []
    if not chunk.get("chunk_id"):
        errors.append("missing chunk_id")
    if not isinstance(chunk.get("page"), int):
        errors.append("missing or invalid page")
    if not chunk.get("context"):
        errors.append("missing context")
    provenance = chunk.get("provenance", {})
    if not provenance.get("page_image_path"):
        errors.append("missing provenance.page_image_path")
    return errors


def build_math_mode_pages(artifact: dict) -> tuple[list[dict], dict]:
    chunks = sorted(
        artifact.get("chunks", []),
        key=lambda chunk: (chunk.get("page", 0), chunk.get("chunk_id", "")),
    )
    pages = []
    excluded = 0
    exclusion_reasons: dict[str, int] = {}
    invalid_chunk_records = 0
    page_image_references_preserved = 0

    for index, chunk in enumerate(chunks, start=1):
        errors = validate_chunk_record(chunk)
        if errors:
            invalid_chunk_records += 1
            excluded += 1
            for error in errors:
                exclusion_reasons[error] = exclusion_reasons.get(error, 0) + 1
            continue
        image_path = chunk["provenance"]["page_image_path"]
        if image_path:
            page_image_references_preserved += 1
        pages.append(
            {
                "page": chunk["page"],
                "text": chunk["context"],
                "image_path": image_path,
                "chunk_id": chunk["chunk_id"],
                "chunk_index": index,
                "paper_id": chunk.get("paper_id", artifact.get("paper_id", "")),
                "source_file": chunk.get("source_file", artifact.get("file_name", "")),
                "section_id": chunk.get("section_id", ""),
                "section_name": chunk.get("section_name", ""),
                "anchor_type": chunk.get("anchor_type", ""),
                "equation_text": chunk.get("equation_text", ""),
                "variable_definitions": chunk.get("variable_definitions", []),
                "assumptions": chunk.get("assumptions", []),
                "boundary_conditions": chunk.get("boundary_conditions", []),
                "inputs": chunk.get("inputs", []),
                "outputs": chunk.get("outputs", []),
                "units": chunk.get("units", []),
                "evidence": chunk.get("evidence", []),
                "source_provenance": chunk.get("provenance", {}),
                "mathematical_chunk": True,
            }
        )

    diagnostics = {
        "mathematical_chunks_included": len(pages),
        "chunks_excluded": excluded,
        "exclusion_reasons": exclusion_reasons,
        "invalid_chunk_records": invalid_chunk_records,
        "page_image_references_preserved": page_image_references_preserved,
        "pages_represented": len({page["page"] for page in pages}),
    }
    return pages, diagnostics


def output_dir_for_mode(chunking_mode: str, output_dir: Path | None = None) -> Path:
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir
    directory = CODEX_PACKET_PAGE_DIR if chunking_mode == "page" else CODEX_PACKET_MATH_DIR
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def prepare_extractor_packets(
    refresh: bool = False,
    chunking_mode: str = "page",
    fallback_to_page: bool = False,
    output_dir: Path | None = None,
    chunk_dir: Path = MATH_CHUNK_DIR,
) -> list[Path]:
    if chunking_mode not in {"page", "math"}:
        raise ValueError(f"Unsupported chunking_mode {chunking_mode!r}")

    papers = load_papers(refresh=refresh)
    packet_dir = output_dir_for_mode(chunking_mode, output_dir=output_dir)
    prompt_path = PROJECT_ROOT / "prompts" / "extractor_prompt.md"
    page_mode_payload = {paper["paper_id"]: sum(len(page["text"]) for page in paper["pages"]) for paper in papers}
    diagnostics = {
        "mode_used": chunking_mode,
        "papers_prepared": len(papers),
        "packets_created": 0,
        "mathematical_chunks_included": 0,
        "chunks_excluded": 0,
        "exclusion_reasons": {},
        "pages_represented": 0,
        "page_image_references_preserved": 0,
        "average_payload_size": 0.0,
        "median_payload_size": 0.0,
        "total_payload_characters": 0,
        "page_mode_payload_characters": sum(page_mode_payload.values()),
        "reduction_percentage": 0.0,
        "invalid_chunk_records": 0,
        "fallback_events": [],
        "papers_with_zero_mathematical_chunks": [],
    }

    math_artifacts: dict[str, dict] = {}
    if chunking_mode == "math":
        try:
            math_artifacts = load_math_chunk_artifacts(chunk_dir=chunk_dir)
        except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
            if not fallback_to_page:
                raise RuntimeError(f"Math chunk mode preparation failed: {exc}") from exc
            diagnostics["fallback_events"].append({"scope": "global", "reason": str(exc)})
            chunking_mode = "page"
            packet_dir = output_dir_for_mode("page", output_dir=output_dir)
            diagnostics["mode_used"] = "page"

    packets = []
    payload_sizes = []
    for paper in papers:
        paper_id = paper["paper_id"]
        if chunking_mode == "page":
            pages = build_page_mode_pages(paper)
        else:
            if paper_id not in math_artifacts:
                if not fallback_to_page:
                    raise RuntimeError(f"Missing math chunk artifact for {paper_id}")
                diagnostics["fallback_events"].append({"scope": paper_id, "reason": "missing math chunk artifact"})
                pages = build_page_mode_pages(paper)
            else:
                pages, math_diag = build_math_mode_pages(math_artifacts[paper_id])
                diagnostics["mathematical_chunks_included"] += math_diag["mathematical_chunks_included"]
                diagnostics["chunks_excluded"] += math_diag["chunks_excluded"]
                diagnostics["invalid_chunk_records"] += math_diag["invalid_chunk_records"]
                diagnostics["pages_represented"] += math_diag["pages_represented"]
                diagnostics["page_image_references_preserved"] += math_diag["page_image_references_preserved"]
                for reason, count in math_diag["exclusion_reasons"].items():
                    diagnostics["exclusion_reasons"][reason] = diagnostics["exclusion_reasons"].get(reason, 0) + count
                if not pages:
                    diagnostics["papers_with_zero_mathematical_chunks"].append(paper_id)

        packet = {
            "packet_version": "1.0",
            "agent": "extractor",
            "paper_id": paper_id,
            "file_name": paper["file_name"],
            "prompt_file": "prompts/extractor_prompt.md",
            "schema_file": "schemas/extraction.schema.json",
            "output_file": extractor_output_file(paper_id, diagnostics["mode_used"]),
            "instructions": (
                "Apply the extractor prompt to every supplied page. Read page images "
                "when text extraction is ambiguous, and write JSON only to output_file."
            ),
            "pages": pages,
        }
        if diagnostics["mode_used"] == "math":
            packet["chunking_mode"] = "math"
            packet["source_chunk_manifest"] = portable_path(chunk_dir / "manifest.json")
        path = packet_dir / f"{paper_id}_extractor_packet.json"
        path.write_text(json.dumps(packet, indent=2, ensure_ascii=False), encoding="utf-8")
        packets.append(path)
        payload_size = sum(len(page.get("text", "")) for page in pages)
        payload_sizes.append(payload_size)

    diagnostics["packets_created"] = len(packets)
    diagnostics["total_payload_characters"] = sum(payload_sizes)
    diagnostics["average_payload_size"] = round(sum(payload_sizes) / len(payload_sizes), 2) if payload_sizes else 0.0
    diagnostics["median_payload_size"] = float(median(payload_sizes)) if payload_sizes else 0.0
    if diagnostics["page_mode_payload_characters"]:
        diagnostics["reduction_percentage"] = round(
            100 * (1 - diagnostics["total_payload_characters"] / diagnostics["page_mode_payload_characters"]),
            2,
        )

    manifest = {
        "workflow_version": "2.0",
        "chunking_mode": diagnostics["mode_used"],
        "paper_count": len(packets),
        "extractor_prompt": prompt_path.relative_to(PROJECT_ROOT).as_posix(),
        "packets": [portable_path(path) for path in packets],
        "extraction_output_dir": portable_path(CODEX_EXTRACTION_DIR),
        "diagnostics_file": portable_path(packet_dir / "diagnostics.json"),
    }
    (packet_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    (packet_dir / "diagnostics.json").write_text(json.dumps(diagnostics, indent=2), encoding="utf-8")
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
    parser.add_argument("--chunking-mode", choices=["page", "math"], default="page")
    parser.add_argument("--fallback-to-page", action="store_true")
    args = parser.parse_args()
    if args.stage == "extractor":
        packets = prepare_extractor_packets(
            refresh=args.refresh,
            chunking_mode=args.chunking_mode,
            fallback_to_page=args.fallback_to_page,
        )
        print(f"Prepared {len(packets)} Codex extractor packets in {output_dir_for_mode(args.chunking_mode)}")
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
