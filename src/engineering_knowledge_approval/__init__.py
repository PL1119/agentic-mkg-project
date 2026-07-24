"""Phase 3C3 explicit approval package."""

from .adapter import adapt_human_decision_to_promotion, apply_promotion_plan, build_promotion_plan_from_human_approval
from .packet_builder import build_human_approval_packet, build_synthetic_candidate_context, load_real_candidate_context, render_packet_markdown
from .validation import validate_approval_result, validate_human_approval_decision, validate_human_approval_packet
from .workflow import build_blank_human_decision_template, run_phase3c3_workflow

__all__ = [
    "adapt_human_decision_to_promotion",
    "apply_promotion_plan",
    "build_blank_human_decision_template",
    "build_human_approval_packet",
    "build_promotion_plan_from_human_approval",
    "build_synthetic_candidate_context",
    "load_real_candidate_context",
    "render_packet_markdown",
    "run_phase3c3_workflow",
    "validate_approval_result",
    "validate_human_approval_decision",
    "validate_human_approval_packet",
]
