"""Phase 3B4 real engineering knowledge promotion package."""

from .approval_policy import approval_policy_summary, recommended_action_is_approval, validate_decision_semantics
from .decision_models import build_promotion_decision, build_record_correction
from .evidence_assessment import classify_hold_reasons, split_gaps
from .graph_promotion import run_real_promotion_workflow
from .promotion_plan import build_graph_promotion_plan
from .proposal_loader import load_explicit_promotion_decisions, load_real_proposal_bundles
from .readiness_scoring import assess_promotion_readiness
from .review_packet import build_review_packet


def compare_governed_query_outcomes(*args, **kwargs):
    from .comparison import compare_governed_query_outcomes as _compare_governed_query_outcomes

    return _compare_governed_query_outcomes(*args, **kwargs)

__all__ = [
    "approval_policy_summary",
    "assess_promotion_readiness",
    "build_graph_promotion_plan",
    "build_promotion_decision",
    "build_record_correction",
    "build_review_packet",
    "classify_hold_reasons",
    "compare_governed_query_outcomes",
    "load_explicit_promotion_decisions",
    "load_real_proposal_bundles",
    "recommended_action_is_approval",
    "run_real_promotion_workflow",
    "split_gaps",
    "validate_decision_semantics",
]
