"""Prompt-building helpers for manual or future LLM implementer runs."""

from __future__ import annotations

import json
from pathlib import Path

from .constants import PROMPT_ROOT


def load_system_prompt() -> str:
    return (PROMPT_ROOT / "implementer_system_prompt.md").read_text(encoding="utf-8")


def load_task_template() -> str:
    return (PROMPT_ROOT / "implementer_task_prompt.md").read_text(encoding="utf-8")


def build_task_prompt(packet: dict) -> str:
    template = load_task_template()
    return template.replace("{{IMPLEMENTER_PACKET_JSON}}", json.dumps(packet, indent=2, ensure_ascii=True))
