"""Deterministic mathematical knowledge chunk builder for Phase 2A."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

try:
    from .config import CODEX_SYNTHESIZED_DIR, MATH_CHUNK_DIR, PROJECT_ROOT, TEXT_DIR
    from .validate_codex_outputs import _schema_errors
except ImportError:  # Supports ``python src/equation_chunking.py``.
    from config import CODEX_SYNTHESIZED_DIR, MATH_CHUNK_DIR, PROJECT_ROOT, TEXT_DIR
    from validate_codex_outputs import _schema_errors


SOURCE_CACHE = TEXT_DIR / "papers_text_and_images.json"
SYNTHESIZED_PATH = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
SCHEMA_PATH = PROJECT_ROOT / "schemas" / "equation_chunk.schema.json"

MATH_SYMBOL_RE = re.compile(r"[=+\-*/^_<>]|\\[A-Za-z]+|[∂∇ΣΠ√∞≈≤≥∈→]")
INLINE_MATH_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9_]*\s*=\s*[^\s].+")
VARIABLE_DEF_RE = re.compile(
    r"\b(where|in this equation|here|with|denotes?|defined as|is the|represents?|corresponds to)\b",
    re.IGNORECASE,
)
ASSUMPTION_RE = re.compile(r"\b(assum(?:e|ing|ption)|neglect|constant|isothermal|semi-infinite)\b", re.IGNORECASE)
BOUNDARY_RE = re.compile(r"\b(boundary condition|initial condition|Dirichlet|Neumann)\b", re.IGNORECASE)
SCIENTIFIC_REL_RE = re.compile(r"\b(proportional to|depends on|as a function of|scales with|relationship between)\b", re.IGNORECASE)
OBJECTIVE_RE = re.compile(r"\b(minimi[sz]e|maximi[sz]e|objective function|loss function)\b", re.IGNORECASE)
ALGORITHM_RE = re.compile(r"\b(update rule|iteration|gradient descent|Adam|recurrence)\b", re.IGNORECASE)
URL_RE = re.compile(r"https?://|www\.|doi:", re.IGNORECASE)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
HEADING_RE = re.compile(r"^\s*(\d+(\.\d+)*|Abstract|References|Appendix)\b", re.IGNORECASE)
PAGE_NUMBER_RE = re.compile(r"^\s*-\s*\d+\s*-\s*$")
CAPTION_RE = re.compile(r"^\s*(figure|table|fig\.)\b", re.IGNORECASE)
REFERENCE_RE = re.compile(r"^\s*\d+\.\s+[A-Z][^.]+", re.IGNORECASE)
STANDARDS_RE = re.compile(r"\b(ISO|DIN|ASTM|EN)\b", re.IGNORECASE)
DB_RE = re.compile(r"\b(database entries|PDF-2|CrossRef)\b", re.IGNORECASE)
AUTHOR_META_RE = re.compile(r"(corresponding author|peer-review under responsibility)", re.IGNORECASE)
EQUATION_INTRO_RE = re.compile(
    r"\b(given by|expressed as|can be written as|represented as|follows|equation|model|objective|criterion)\b",
    re.IGNORECASE,
)
EQUATION_NUMBER_ONLY_RE = re.compile(r"^\(?\d+\)?$")
CHEMICAL_COMPOSITION_RE = re.compile(r"(?:[A-Z][a-z]?\-?\d+(?:\.\d+)?){3,}")
COMPOSITION_TOKEN_RE = re.compile(r"[A-Z][a-z]?\-?\d+(?:\.\d+)?")
RELATION_PARAM_RE = re.compile(
    r"\b(temperature|power|speed|density|enthalpy|pressure|time|radius|conductivity|velocity|porosity|depth|width|distance|parameter)\b",
    re.IGNORECASE,
)
DOEHLERT_VAR_RE = re.compile(r"\bX\d\b")


def schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def portable_path(path: str | Path) -> str:
    candidate = Path(path)
    try:
        value = str(candidate.resolve().relative_to(PROJECT_ROOT.resolve()))
    except Exception:
        value = str(candidate)
    return value.replace("\\", "/")


def load_papers(source_cache: Path = SOURCE_CACHE) -> list[dict]:
    return json.loads(source_cache.read_text(encoding="utf-8"))


def load_section_lookup(synthesized_path: Path = SYNTHESIZED_PATH) -> dict[tuple[str, int], dict]:
    if not synthesized_path.exists():
        return {}
    synthesized = json.loads(synthesized_path.read_text(encoding="utf-8"))
    lookup = {}
    for paper in synthesized.get("hierarchy", []):
        paper_id = paper.get("paper_id", "")
        for section in paper.get("sections", []):
            section_info = {"section_id": section.get("id", ""), "section_name": section.get("name", "")}
            for page in section.get("pages", []):
                lookup[(paper_id, page)] = section_info
    return lookup


def normalize_page_text(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = re.sub(r"([A-Za-z]{2,})-\s*\n\s*([a-z]{2,})", r"\1\2", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    text = re.sub(r"[ \t]+", " ", text)
    lines = [line.strip() for line in text.split("\n")]
    cleaned = [line for line in lines if line and not PAGE_NUMBER_RE.match(line)]
    return "\n".join(cleaned).strip()


def preprocess_lines(text: str) -> list[str]:
    normalized = normalize_page_text(text)
    return [line.strip() for line in normalized.split("\n") if line.strip()]


def should_ignore_line(line: str) -> bool:
    lowered = line.lower().strip()
    if not lowered:
        return True
    if URL_RE.search(line) or EMAIL_RE.search(line):
        return True
    if CAPTION_RE.match(line) or REFERENCE_RE.match(line):
        return True
    if AUTHOR_META_RE.search(line) or DB_RE.search(line):
        return True
    if STANDARDS_RE.search(line) and "=" not in line and len(line.split()) < 18:
        return True
    if CHEMICAL_COMPOSITION_RE.search(line):
        return True
    if "frontiersin.org" in lowered or "crossref" in lowered:
        return True
    if "published by" in lowered or "open access article" in lowered:
        return True
    if ".org/" in lowered and "=" not in line:
        return True
    if len(re.findall(r"\b\w+\b", line)) > 70 and "=" not in line and not SCIENTIFIC_REL_RE.search(line):
        return True
    return False


def looks_like_material_composition(line: str) -> bool:
    tokens = COMPOSITION_TOKEN_RE.findall(line)
    if len(tokens) >= 2 and "=" not in line and "\\" not in line:
        return True
    lowered = line.lower()
    if any(word in lowered for word in ("alloy", "composition", "ti-6al-4v", "inconel", "316l")) and "-" in line and "=" not in line:
        return True
    return False


def is_equation_like_line(line: str) -> bool:
    if should_ignore_line(line):
        return False
    if looks_like_material_composition(line):
        return False
    if EQUATION_NUMBER_ONLY_RE.fullmatch(line.strip()):
        return False
    word_count = len(re.findall(r"\b\w+\b", line))
    symbol_count = len(MATH_SYMBOL_RE.findall(line))
    operator_count = len(re.findall(r"[=+\-*/^_<>]", line))
    digit_count = len(re.findall(r"\d", line))
    greek_or_tex = "\\" in line or any(ch in line for ch in "∂∇ΣΠ≈≤≥")
    if "=" in line and symbol_count >= 2 and word_count <= 40:
        return True
    if greek_or_tex and symbol_count >= 2 and word_count <= 35:
        return True
    if operator_count >= 3 and digit_count >= 1 and word_count <= 25:
        return True
    if DOEHLERT_VAR_RE.search(line) and operator_count >= 2 and word_count <= 25:
        return True
    if INLINE_MATH_RE.search(line) and word_count <= 30:
        return True
    return False


def classify_text_anchor(line: str) -> str | None:
    if should_ignore_line(line):
        return None
    if looks_like_material_composition(line):
        return None
    if BOUNDARY_RE.search(line):
        return "boundary_condition_block"
    if OBJECTIVE_RE.search(line):
        return "optimization_objective"
    if ALGORITHM_RE.search(line):
        return "algorithm_update_rule"
    if (
        SCIENTIFIC_REL_RE.search(line)
        and len(line.split()) <= 26
        and RELATION_PARAM_RE.search(line)
        and (
            re.search(r"\d", line)
            or "function of" in line.lower()
            or "proportional" in line.lower()
            or "scales with" in line.lower()
        )
    ):
        return "scientific_relationship"
    return None


def line_is_definition(line: str) -> bool:
    return bool(VARIABLE_DEF_RE.search(line)) and not should_ignore_line(line)


def line_is_assumption(line: str) -> bool:
    return bool(ASSUMPTION_RE.search(line)) and not should_ignore_line(line)


def line_is_continuation(line: str) -> bool:
    stripped = line.strip()
    if should_ignore_line(stripped):
        return False
    if stripped.endswith(":"):
        return True
    if stripped.endswith(("=", "+", "-", "/", "(", "[")):
        return True
    if stripped.startswith(("where", "with", "and", "or", "in which")):
        return True
    return False


def line_starts_new_topic(line: str) -> bool:
    return bool(HEADING_RE.match(line) or CAPTION_RE.match(line) or REFERENCE_RE.match(line) or should_ignore_line(line))


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [part.strip() for part in parts if part.strip()]


def trim_relationship_context(lines: list[str]) -> str:
    sentences = split_sentences(" ".join(lines))
    keep = []
    for index, sentence in enumerate(sentences):
        if SCIENTIFIC_REL_RE.search(sentence):
            start = max(0, index - 1)
            end = min(len(sentences), index + 2)
            keep = sentences[start:end]
            break
    return " ".join(keep or sentences[:2]).strip()


def extract_definition_spans(lines: list[str]) -> list[str]:
    spans = []
    for line in lines:
        if not line_is_definition(line):
            continue
        sentences = split_sentences(line)
        matching = [sentence for sentence in sentences if VARIABLE_DEF_RE.search(sentence)]
        if matching:
            spans.extend(matching[:2])
        else:
            spans.append(line)
    return dedupe_preserve_order(spans)


def dedupe_preserve_order(values: list[str]) -> list[str]:
    seen = set()
    output = []
    for value in values:
        if value not in seen:
            seen.add(value)
            output.append(value)
    return output


def stable_chunk_id(paper_id: str, page: int, anchor_type: str, context: str) -> str:
    digest = hashlib.sha1(context.encode("utf-8")).hexdigest()[:10]
    return f"{paper_id}_p{page:03d}_{anchor_type}_{digest}"


def normalize_overlap_text(text: str) -> set[str]:
    return set(re.findall(r"[A-Za-z0-9_]+", text.lower()))


def overlap_ratio(left: str, right: str) -> float:
    left_tokens = normalize_overlap_text(left)
    right_tokens = normalize_overlap_text(right)
    if not left_tokens or not right_tokens:
        return 0.0
    return len(left_tokens & right_tokens) / min(len(left_tokens), len(right_tokens))


def extend_equation_span(lines: list[str], start: int) -> tuple[int, int]:
    span_start = start
    span_end = start
    if start > 0 and EQUATION_INTRO_RE.search(lines[start - 1]) and len(lines[start - 1].split()) <= 25:
        span_start = start - 1

    while span_end + 1 < len(lines):
        next_line = lines[span_end + 1]
        if line_starts_new_topic(next_line):
            break
        if is_equation_like_line(next_line):
            span_end += 1
            continue
        if line_is_definition(next_line) or line_is_assumption(next_line) or BOUNDARY_RE.search(next_line):
            span_end += 1
            continue
        if line_is_continuation(lines[span_end]) and len(next_line.split()) <= 35:
            span_end += 1
            continue
        break
    return span_start, span_end


def extend_text_anchor_span(lines: list[str], start: int) -> tuple[int, int]:
    span_start = start
    span_end = start
    while span_end + 1 < len(lines):
        next_line = lines[span_end + 1]
        if line_starts_new_topic(next_line):
            break
        if line_is_definition(next_line) or line_is_assumption(next_line) or is_equation_like_line(next_line):
            span_end += 1
            continue
        if len(next_line.split()) <= 30 and not should_ignore_line(next_line):
            span_end += 1
        break
    return span_start, span_end


def equation_text_from_lines(lines: list[str]) -> str:
    parts = [line for line in lines if is_equation_like_line(line)]
    cleaned = []
    for part in parts:
        if EQUATION_NUMBER_ONLY_RE.fullmatch(part.strip()):
            continue
        cleaned.append(part)
    return " ".join(cleaned).strip()


def build_chunk_from_span(
    paper_id: str,
    page: int,
    section_info: dict,
    source_file: str,
    lines: list[str],
    span_start: int,
    span_end: int,
    anchor_type: str,
) -> dict | None:
    span_lines = [line for line in lines[span_start : span_end + 1] if not should_ignore_line(line)]
    if not span_lines:
        return None
    context = " ".join(span_lines).strip()
    if not context:
        return None
    if anchor_type == "scientific_relationship":
        context = trim_relationship_context(span_lines)
        span_lines = split_sentences(context)
    equation_text = equation_text_from_lines(span_lines) if anchor_type != "scientific_relationship" else ""
    if not equation_text and anchor_type == "displayed_equation":
        return None
    if equation_text and len(equation_text) < 6 and EQUATION_NUMBER_ONLY_RE.fullmatch(equation_text):
        return None
    variable_definitions = extract_definition_spans(span_lines)
    return {
        "chunk_id": stable_chunk_id(paper_id, page, anchor_type, context),
        "paper_id": paper_id,
        "page": page,
        "section_id": section_info["section_id"],
        "section_name": section_info["section_name"],
        "source_file": source_file,
        "anchor_type": anchor_type,
        "equation_text": equation_text,
        "context": context,
        "variable_definitions": variable_definitions,
        "provenance": {
            "text_source": portable_path(SOURCE_CACHE),
            "page_image_path": "",
        },
        "_span_start": span_start,
        "_span_end": span_end,
    }


def is_fragmentary_chunk(chunk: dict) -> bool:
    context_words = len(chunk["context"].split())
    equation = chunk["equation_text"]
    if context_words <= 12:
        return True
    if equation.endswith(("+", "-", "=", ":", "with")):
        return True
    if len(equation.split()) <= 4 and "=" not in equation and chunk["anchor_type"] == "displayed_equation":
        return True
    return False


def merge_adjacent_fragments(chunks: list[dict]) -> list[dict]:
    if not chunks:
        return []
    chunks = sorted(chunks, key=lambda item: (item["paper_id"], item["page"], item["_span_start"]))
    merged = []
    for chunk in chunks:
        if not merged:
            merged.append(chunk)
            continue
        previous = merged[-1]
        adjacent = (
            previous["paper_id"] == chunk["paper_id"]
            and previous["page"] == chunk["page"]
            and chunk["_span_start"] - previous["_span_end"] <= 1
        )
        if not adjacent:
            merged.append(chunk)
            continue
        both_equations = previous["anchor_type"] == chunk["anchor_type"] == "displayed_equation"
        if both_equations and (is_fragmentary_chunk(previous) or is_fragmentary_chunk(chunk)):
            previous["context"] = f"{previous['context']} {chunk['context']}".strip()
            previous["equation_text"] = f"{previous['equation_text']} {chunk['equation_text']}".strip()
            previous["variable_definitions"] = dedupe_preserve_order(previous["variable_definitions"] + chunk["variable_definitions"])
            previous["_span_end"] = chunk["_span_end"]
            previous["chunk_id"] = stable_chunk_id(previous["paper_id"], previous["page"], previous["anchor_type"], previous["context"])
            continue
        merged.append(chunk)
    return merged


def suppress_near_duplicates(chunks: list[dict]) -> tuple[list[dict], int]:
    kept = []
    removed = 0
    for chunk in chunks:
        discard = False
        for index, previous in enumerate(kept):
            if previous["paper_id"] != chunk["paper_id"] or previous["page"] != chunk["page"]:
                continue
            overlap = overlap_ratio(previous["context"], chunk["context"])
            if overlap < 0.72:
                continue
            prev_score = len(previous["equation_text"]) + len(previous["variable_definitions"]) * 40 + len(previous["context"]) / 10
            new_score = len(chunk["equation_text"]) + len(chunk["variable_definitions"]) * 40 + len(chunk["context"]) / 10
            if new_score > prev_score:
                kept[index] = chunk
            removed += 1
            discard = True
            break
        if not discard:
            kept.append(chunk)
    return kept, removed


def detect_chunks_for_page(page_record: dict, section_lookup: dict[tuple[str, int], dict]) -> tuple[list[dict], bool]:
    paper_id = page_record["paper_id"]
    page = int(page_record["page"])
    section_info = section_lookup.get((paper_id, page), {"section_id": "", "section_name": ""})
    lines = preprocess_lines(page_record.get("text", ""))
    if not lines:
        return [], True

    source_file = page_record.get("file_name", "")
    image_path = portable_path(page_record.get("image_path", ""))
    provisional = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if should_ignore_line(line):
            index += 1
            continue

        anchor_type = None
        span_start = index
        span_end = index
        if is_equation_like_line(line):
            anchor_type = "displayed_equation"
            span_start, span_end = extend_equation_span(lines, index)
        else:
            anchor_type = classify_text_anchor(line)
            if anchor_type:
                span_start, span_end = extend_text_anchor_span(lines, index)

        if anchor_type:
            chunk = build_chunk_from_span(
                paper_id=paper_id,
                page=page,
                section_info=section_info,
                source_file=source_file,
                lines=lines,
                span_start=span_start,
                span_end=span_end,
                anchor_type=anchor_type,
            )
            if chunk:
                chunk["provenance"]["page_image_path"] = image_path
                provisional.append(chunk)
            index = span_end + 1
            continue
        index += 1

    provisional = merge_adjacent_fragments(provisional)
    chunks, _ = suppress_near_duplicates(provisional)
    for chunk in chunks:
        chunk.pop("_span_start", None)
        chunk.pop("_span_end", None)
    return chunks, not chunks


def validate_chunk_artifact(document: dict) -> list[str]:
    return _schema_errors(document, schema())


def build_chunk_artifacts(
    papers: list[dict] | None = None,
    section_lookup: dict[tuple[str, int], dict] | None = None,
) -> tuple[list[dict], dict]:
    papers = papers if papers is not None else load_papers()
    section_lookup = section_lookup if section_lookup is not None else load_section_lookup()

    paper_artifacts = []
    all_chunks = []
    pages_processed = 0
    pages_skipped = []
    anchor_counts = Counter()
    chunks_with_variable_definitions = 0
    duplicate_contexts = Counter()
    paper_distribution = {}
    near_duplicate_pairs = 0

    for paper in papers:
        paper_chunks = []
        for page_record in paper.get("pages", []):
            pages_processed += 1
            chunks, skipped = detect_chunks_for_page(page_record, section_lookup)
            if skipped:
                pages_skipped.append({"paper_id": paper["paper_id"], "page": page_record["page"]})
            for i, chunk in enumerate(chunks):
                anchor_counts[chunk["anchor_type"]] += 1
                if chunk["variable_definitions"]:
                    chunks_with_variable_definitions += 1
                duplicate_contexts[chunk["context"]] += 1
                for previous in chunks[:i]:
                    if overlap_ratio(previous["context"], chunk["context"]) >= 0.72:
                        near_duplicate_pairs += 1
            paper_chunks.extend(chunks)
        paper_distribution[paper["paper_id"]] = len(paper_chunks)
        artifact = {
            "paper_id": paper["paper_id"],
            "file_name": paper.get("file_name", ""),
            "chunk_count": len(paper_chunks),
            "chunks": paper_chunks,
        }
        paper_artifacts.append(artifact)
        all_chunks.extend(paper_chunks)

    total_source_chars = sum(len(page.get("text", "")) for paper in papers for page in paper.get("pages", []))
    total_chunk_chars = sum(len(chunk["context"]) for chunk in all_chunks)
    diagnostics = {
        "papers_processed": len(papers),
        "pages_processed": pages_processed,
        "pages_skipped": pages_skipped,
        "chunk_count": len(all_chunks),
        "anchor_type_counts": dict(anchor_counts),
        "average_chunk_size": round(total_chunk_chars / len(all_chunks), 2) if all_chunks else 0.0,
        "compression_ratio": round(total_chunk_chars / total_source_chars, 4) if total_source_chars else 0.0,
        "chunks_with_variable_definitions": chunks_with_variable_definitions,
        "duplicate_chunks": [{"context": context, "count": count} for context, count in duplicate_contexts.items() if count > 1],
        "near_duplicate_chunk_pairs": near_duplicate_pairs,
        "paper_chunk_distribution": paper_distribution,
    }
    return paper_artifacts, diagnostics


def write_chunk_artifacts(
    output_dir: Path = MATH_CHUNK_DIR,
    papers: list[dict] | None = None,
    section_lookup: dict[tuple[str, int], dict] | None = None,
) -> tuple[list[dict], dict, list[Path]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paper_artifacts, diagnostics = build_chunk_artifacts(papers=papers, section_lookup=section_lookup)
    written_paths = []
    for artifact in paper_artifacts:
        path = output_dir / f"{artifact['paper_id']}_chunks.json"
        path.write_text(json.dumps(artifact, indent=2), encoding="utf-8")
        written_paths.append(path)
    diagnostics_path = output_dir / "diagnostics.json"
    diagnostics_path.write_text(json.dumps(diagnostics, indent=2), encoding="utf-8")
    written_paths.append(diagnostics_path)
    manifest_path = output_dir / "manifest.json"
    manifest = {
        "workflow_version": "2A",
        "source_cache": portable_path(SOURCE_CACHE),
        "diagnostics_file": portable_path(diagnostics_path),
        "artifacts": [portable_path(path) for path in written_paths if path.name.endswith("_chunks.json")],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    written_paths.append(manifest_path)
    return paper_artifacts, diagnostics, written_paths


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(MATH_CHUNK_DIR))
    args = parser.parse_args()
    _, diagnostics, written_paths = write_chunk_artifacts(output_dir=Path(args.output_dir))
    print(json.dumps({"diagnostics": diagnostics, "written_files": [str(path) for path in written_paths]}, indent=2))


if __name__ == "__main__":
    main()
