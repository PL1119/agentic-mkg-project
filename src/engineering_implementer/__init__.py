"""Phase 3C1 engineering implementer package."""

from .constants import OUTPUT_ROOT, PROMPT_ROOT, SCHEMA_ROOT
from .implementer import (
    build_engineering_implementation_proposal,
    build_implementer_input_packet,
    build_proposal_from_retrieval_result,
    render_implementation_proposal_markdown,
    run_phase3c1_evaluation_suite,
)
from .parser import parse_implementation_proposal_json
from .request_models import EngineeringImplementerRequest, build_implementer_request
from .serialization import load_implementation_document, write_implementation_document
from .validation import (
    validate_implementation_proposal_document,
    validate_implementer_input_packet,
    validate_implementer_request,
)

__all__ = [
    "EngineeringImplementerRequest",
    "OUTPUT_ROOT",
    "PROMPT_ROOT",
    "SCHEMA_ROOT",
    "build_engineering_implementation_proposal",
    "build_implementer_input_packet",
    "build_implementer_request",
    "build_proposal_from_retrieval_result",
    "load_implementation_document",
    "parse_implementation_proposal_json",
    "render_implementation_proposal_markdown",
    "run_phase3c1_evaluation_suite",
    "validate_implementation_proposal_document",
    "validate_implementer_input_packet",
    "validate_implementer_request",
    "write_implementation_document",
]
