"""Offline engineering-knowledge Verifier prototype for Phase 3A3."""

from .checks import run_deterministic_checks
from .constants import (
    ASSESSMENT_MODE,
    VERIFIER_IDENTITY,
    VERIFIER_INPUT_SCHEMA_VERSION,
    VERIFIER_OUTPUT_ROOT,
    VERIFIER_OUTPUT_SCHEMA_VERSION,
    VERIFIER_VERSION,
)
from .diagnostics import build_review_report_markdown, build_verifier_diagnostics_markdown, summarize_verifier_run
from .input_packets import (
    VerifierInputPacket,
    build_verifier_packets,
    generate_verifier_packet_id,
    inspect_phase3a2_outputs,
    validate_verifier_input_packet_document,
)
from .output_models import (
    CategoryStatus,
    EngineeringKnowledgeVerificationResult,
    ParsedVerifierOutput,
    RecommendedLifecycleStatus,
    ReviewedProposal,
    Severity,
    VerificationCategory,
    VerificationCheckResult,
    VerifierOutput,
    VerifierRejectedOutput,
)
from .parser import parse_verifier_output
from .prompt_builder import build_verifier_prompt_bundle, render_packet_json
from .proposal_review import build_reviewed_proposal
from .verifier import build_verifier_output_for_packet, build_verification_result, run_offline_verifier_pilot

__all__ = [
    "ASSESSMENT_MODE",
    "CategoryStatus",
    "EngineeringKnowledgeVerificationResult",
    "ParsedVerifierOutput",
    "RecommendedLifecycleStatus",
    "ReviewedProposal",
    "Severity",
    "VERIFIER_IDENTITY",
    "VERIFIER_INPUT_SCHEMA_VERSION",
    "VERIFIER_OUTPUT_ROOT",
    "VERIFIER_OUTPUT_SCHEMA_VERSION",
    "VERIFIER_VERSION",
    "VerificationCategory",
    "VerificationCheckResult",
    "VerifierInputPacket",
    "VerifierOutput",
    "VerifierRejectedOutput",
    "build_review_report_markdown",
    "build_reviewed_proposal",
    "build_verification_result",
    "build_verifier_diagnostics_markdown",
    "build_verifier_output_for_packet",
    "build_verifier_packets",
    "build_verifier_prompt_bundle",
    "generate_verifier_packet_id",
    "inspect_phase3a2_outputs",
    "parse_verifier_output",
    "render_packet_json",
    "run_deterministic_checks",
    "run_offline_verifier_pilot",
    "summarize_verifier_run",
    "validate_verifier_input_packet_document",
]
