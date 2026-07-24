"""Phase 3C2 engineering implementation verifier."""

from .constants import OUTPUT_ROOT, PROMPT_ROOT, SCHEMA_ROOT
from .input_packets import build_verification_packet_from_paths
from .parser import parse_revision_request_json, parse_verification_result_json
from .serialization import load_verification_document, write_verification_document
from .validation import validate_revision_request, validate_verification_packet, validate_verification_result
from .verifier import build_verification_result, render_verification_markdown
from .workflow import run_phase3c2_verification_pilot

__all__ = [
    "OUTPUT_ROOT",
    "PROMPT_ROOT",
    "SCHEMA_ROOT",
    "build_verification_packet_from_paths",
    "build_verification_result",
    "load_verification_document",
    "parse_revision_request_json",
    "parse_verification_result_json",
    "render_verification_markdown",
    "run_phase3c2_verification_pilot",
    "validate_revision_request",
    "validate_verification_packet",
    "validate_verification_result",
    "write_verification_document",
]
