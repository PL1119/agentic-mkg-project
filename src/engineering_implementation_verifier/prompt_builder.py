"""Prompt helpers for manual Phase 3C2 review orchestration."""

from __future__ import annotations

import json

from .constants import PROMPT_ROOT


def load_system_prompt() -> str:
    return (PROMPT_ROOT / "verifier_system_prompt.md").read_text(encoding="utf-8")


def load_task_prompt_template() -> str:
    return (PROMPT_ROOT / "verifier_task_prompt.md").read_text(encoding="utf-8")


def build_task_prompt(packet: dict) -> str:
    return load_task_prompt_template().replace("{{VERIFICATION_PACKET_JSON}}", json.dumps(packet, indent=2, ensure_ascii=True))
