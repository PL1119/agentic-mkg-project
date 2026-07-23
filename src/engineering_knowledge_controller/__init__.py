"""Offline Engineering Knowledge Graph Update Controller prototype for Phase 3A4."""

from .constants import (
    CONTROLLER_IDENTITY,
    CONTROLLER_INPUT_SCHEMA_VERSION,
    CONTROLLER_OUTPUT_ROOT,
    CONTROLLER_OUTPUT_SCHEMA_VERSION,
    CONTROLLER_VERSION,
)
from .controller import run_offline_controller_pilot
from .diagnostics import (
    build_controller_diagnostics_markdown,
    build_recommendation_report_markdown,
    summarize_controller_run,
)
from .input_packets import build_controller_packets, generate_controller_packet_id, inspect_phase3a3_outputs, validate_controller_input_packet_document
from .output_models import ControllerDecision, ControllerInputPacket, ControllerTraceability, DecisionSeverity, GraphAction, ProposalTraceabilityRecord
from .rules import evaluate_controller_packet, generate_decision_id, validate_controller_decision_document

__all__ = [
    "CONTROLLER_IDENTITY",
    "CONTROLLER_INPUT_SCHEMA_VERSION",
    "CONTROLLER_OUTPUT_ROOT",
    "CONTROLLER_OUTPUT_SCHEMA_VERSION",
    "CONTROLLER_VERSION",
    "ControllerDecision",
    "ControllerInputPacket",
    "ControllerTraceability",
    "DecisionSeverity",
    "GraphAction",
    "ProposalTraceabilityRecord",
    "build_controller_diagnostics_markdown",
    "build_controller_packets",
    "build_recommendation_report_markdown",
    "evaluate_controller_packet",
    "generate_controller_packet_id",
    "generate_decision_id",
    "inspect_phase3a3_outputs",
    "run_offline_controller_pilot",
    "summarize_controller_run",
    "validate_controller_decision_document",
    "validate_controller_input_packet_document",
]
