"""Read-only artifact loading for Phase 3B5."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from .constants import (
    BUILDER_OUTPUT_ROOT,
    CONTROLLER_OUTPUT_ROOT,
    MATH_CHUNK_OUTPUT_ROOT,
    PAGE_IMAGE_OUTPUT_ROOT,
    PROMOTION_OUTPUT_ROOT,
    TARGET_CANDIDATES,
    VERIFIED_OUTPUT_ROOT,
    VERIFIER_OUTPUT_ROOT,
)


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _excerpt(text: str, needle: str, width: int = 240) -> str:
    normalized = text.replace("\r\n", "\n")
    index = normalized.find(needle)
    if index < 0:
        return needle
    start = max(0, index - 40)
    end = min(len(normalized), index + len(needle) + width)
    return normalized[start:end].strip()


def _find_page_images(paper_id: str, pages: list[int]) -> list[str]:
    results = []
    for page in pages:
        candidate = PAGE_IMAGE_OUTPUT_ROOT / paper_id / f"page_{page:03d}.png"
        if candidate.exists():
            results.append(candidate.as_posix())
    return results


def _candidate_catalog() -> dict[str, dict[str, Any]]:
    return {
        "temperature_dependent_recoil_pressure": {
            "record_id": "ekr_eq_d7bc51d39e69",
            "builder_proposal_id": "proposal_4a55d1e7f01b",
            "reviewed_proposal_id": "proposal_956b3c02ad2e",
            "verification_result_id": "ver_d5763c79191a",
            "controller_decision_id": "controller_decision_84ed859d872a",
            "builder_packet_id": "builder_packet_40cdd4e0e1cd",
            "review_packet_path": "outputs/engineering_knowledge_promotion/review_packets/proposal_4a55d1e7f01b.json",
            "audit_path": "outputs/engineering_knowledge_promotion/audits/proposal_4a55d1e7f01b.json",
            "equation_ids": ["paper_03_eq_002"],
            "paper_id": "paper_03",
            "source_file": "paper_03_melt_pool_geometry_sph.pdf",
            "pages": [3],
            "section_ids": ["paper_03_section_model"],
            "section_names": ["2. Numerical method"],
            "chunk_ids": ["paper_03_p003_displayed_equation_2b62e107e5"],
            "verified_artifact": VERIFIED_OUTPUT_ROOT / "paper_03_verified.json",
            "math_chunk_artifact": MATH_CHUNK_OUTPUT_ROOT / "paper_03_chunks.json",
            "direct_texts": {
                "equation": "where Pa is the ambient pressure, Hv the enthalpy of evaporation, Mm the molar weight, R the molar gas constant, and Tv the boiling temperature.",
                "importance": "The recoil pressure induced by the evaporation process occurring at the surface of a melt pool is the main mechanism of keyhole generation during laser-metal processing.",
                "application": "This term acts on the SPH particle located on the melt pool surface.",
                "implementation": "an additional force per unit mass associated with the recoil pressure, p^, is included in the momentum equation of particle i",
            },
        },
        "effective_absorptivity_model": {
            "record_id": "ekr_model_da243e9d3b62",
            "builder_proposal_id": "proposal_5179c5e04037",
            "reviewed_proposal_id": "proposal_bca82bb1ebfb",
            "verification_result_id": "ver_d3e7f5001186",
            "controller_decision_id": "controller_decision_2c7a1dc21830",
            "builder_packet_id": "builder_packet_632afdf2353c",
            "review_packet_path": "outputs/engineering_knowledge_promotion/review_packets/proposal_5179c5e04037.json",
            "audit_path": "outputs/engineering_knowledge_promotion/audits/proposal_5179c5e04037.json",
            "equation_ids": ["paper_02_eq_001"],
            "paper_id": "paper_02",
            "source_file": "paper_02_analytical_molten_pool.pdf",
            "pages": [3, 4, 5],
            "section_ids": ["paper_02_section_model"],
            "section_names": ["2. Analytical Modeling"],
            "chunk_ids": ["paper_02_p003_displayed_equation_b29ffaa233"],
            "verified_artifact": VERIFIED_OUTPUT_ROOT / "paper_02_verified.json",
            "math_chunk_artifact": MATH_CHUNK_OUTPUT_ROOT / "paper_02_chunks.json",
            "direct_texts": {
                "equation": "Ae = 0.70 (1 - e^-0.66 bAm L*th)",
                "importance": "Laser absorptivity has a significant influence on the energy input to the material in LPBF.",
                "application": "The absorptivity, thermal properties of the material, and process conditions were the inputs for the analytical thermal model.",
                "implementation": "where, Ae represents the effective absorptivity, which will be used as the input absorptivity for the thermal model.",
                "invalidity": "When the process conditions enter the keyhole-mode melting regime, the predictions of molten pool depth cannot capture the variation of experimental results very well.",
            },
        },
        "porosity_response_surface": {
            "record_id": "ekr_model_e9d8ea42bf35",
            "builder_proposal_id": "proposal_309b0cafcad4",
            "reviewed_proposal_id": "proposal_57bf0a1335ad",
            "verification_result_id": "ver_566e1caf4972",
            "controller_decision_id": "controller_decision_53c689eda550",
            "builder_packet_id": "builder_packet_3846a44095be",
            "review_packet_path": "outputs/engineering_knowledge_promotion/review_packets/proposal_309b0cafcad4.json",
            "audit_path": "outputs/engineering_knowledge_promotion/audits/proposal_309b0cafcad4.json",
            "equation_ids": ["paper_05_eq_001"],
            "paper_id": "paper_05",
            "source_file": "paper_05_titanium_optimization.pdf",
            "pages": [1, 3, 6, 17],
            "section_ids": ["paper_05_section_optimization"],
            "section_names": ["2.1 Process parameter optimization"],
            "chunk_ids": [],
            "verified_artifact": VERIFIED_OUTPUT_ROOT / "paper_05_verified.json",
            "math_chunk_artifact": MATH_CHUNK_OUTPUT_ROOT / "paper_05_chunks.json",
            "direct_texts": {
                "equation": "A second-order polynomial function was used to describe the influence of three process parameters on porosity.",
                "importance": "a design of experiments is used in order to establish a process window on laser power, hatch distance, and scanning speed to minimize volume porosity in the as-printed state.",
                "application": "X1, X2, and X3 are scanning speed, laser power, and hatch distance; coefficients are fitted by ordinary least squares.",
                "invalidity": "The paper reports that the response surface does not completely describe very high porosity and is validated mainly for small specimens.",
            },
        },
    }


def stable_id(prefix: str, value: Any) -> str:
    digest = hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()[:12]
    return f"{prefix}_{digest}"


def load_candidate_bundle(candidate_key: str) -> dict[str, Any]:
    if candidate_key not in TARGET_CANDIDATES:
        raise KeyError(candidate_key)
    catalog = _candidate_catalog()[candidate_key]
    record_path = BUILDER_OUTPUT_ROOT / "validated_records" / f"{catalog['record_id']}.json"
    proposal_path = BUILDER_OUTPUT_ROOT / "update_proposals" / f"{catalog['builder_proposal_id']}.json"
    reviewed_path = VERIFIER_OUTPUT_ROOT / "reviewed_proposals" / f"{catalog['reviewed_proposal_id']}.json"
    controller_path = CONTROLLER_OUTPUT_ROOT / "decisions" / f"{catalog['controller_decision_id']}.json"
    traceability_path = CONTROLLER_OUTPUT_ROOT / "traceability" / f"{catalog['controller_decision_id']}.json"
    review_packet_path = Path(catalog["review_packet_path"])
    audit_path = Path(catalog["audit_path"])
    verified = _read_json(catalog["verified_artifact"])
    verified_text = "\n".join(item.get("text", "") for item in verified.get("verifier_evidence", []))
    return {
        "candidate_key": candidate_key,
        "catalog": deepcopy(catalog),
        "record": _read_json(record_path),
        "proposal": _read_json(proposal_path),
        "reviewed_proposal": _read_json(reviewed_path),
        "controller_decision": _read_json(controller_path),
        "controller_traceability": _read_json(traceability_path),
        "review_packet": _read_json(review_packet_path),
        "audit": _read_json(audit_path),
        "verified_artifact": verified,
        "verified_text": verified_text,
        "math_chunks": _read_json(catalog["math_chunk_artifact"]),
        "page_image_references": _find_page_images(catalog["paper_id"], catalog["pages"]),
    }


def make_source_reference(
    bundle: dict[str, Any],
    source_type: str,
    text: str,
    evidence_id: str | None = None,
    page: int | None = None,
) -> dict[str, Any]:
    catalog = bundle["catalog"]
    artifact = catalog["verified_artifact"]
    return {
        "source_type": source_type,
        "artifact_path": artifact.as_posix(),
        "paper_id": catalog["paper_id"],
        "page": page or (catalog["pages"][0] if catalog["pages"] else None),
        "section_id": catalog["section_ids"][0] if catalog["section_ids"] else None,
        "section_name": catalog["section_names"][0] if catalog["section_names"] else None,
        "chunk_id": catalog["chunk_ids"][0] if catalog["chunk_ids"] else None,
        "evidence_id": evidence_id,
        "text": _excerpt(bundle["verified_text"], text),
    }
