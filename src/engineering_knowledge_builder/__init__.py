"""Offline Builder prototype for Phase 3A2."""

from .builder import (
    BuilderOutput,
    build_candidate_record,
    build_output_for_packet,
    run_offline_builder_pilot,
)
from .constants import BUILDER_OUTPUT_SCHEMA_VERSION, BUILDER_VERSION
from .diagnostics import build_diagnostics_markdown, build_review_markdown, summarize_builder_run
from .input_packets import (
    BUILDER_INPUT_SCHEMA_VERSION,
    BuilderInputPacket,
    PacketEvidence,
    build_pilot_packets,
    generate_packet_id,
    inspect_available_source_artifacts,
)
from .output_models import BuilderRejectedCandidate, ParsedBuilderOutput, ParsedCandidate
from .parser import parse_builder_output
from .proposal_conversion import convert_records_to_add_record_proposals
from .prompt_builder import build_builder_prompt_bundle, render_packet_json

__all__ = [
    "BUILDER_INPUT_SCHEMA_VERSION",
    "BUILDER_OUTPUT_SCHEMA_VERSION",
    "BUILDER_VERSION",
    "BuilderInputPacket",
    "BuilderOutput",
    "BuilderRejectedCandidate",
    "PacketEvidence",
    "ParsedBuilderOutput",
    "ParsedCandidate",
    "build_candidate_record",
    "build_builder_prompt_bundle",
    "build_diagnostics_markdown",
    "build_output_for_packet",
    "build_pilot_packets",
    "build_review_markdown",
    "convert_records_to_add_record_proposals",
    "generate_packet_id",
    "inspect_available_source_artifacts",
    "parse_builder_output",
    "render_packet_json",
    "run_offline_builder_pilot",
    "summarize_builder_run",
]
