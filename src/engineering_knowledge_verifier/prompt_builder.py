"""Prompt assembly for the offline engineering-knowledge Verifier."""

from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

from .constants import PROJECT_ROOT


PROMPT_DIR = PROJECT_ROOT / "prompts" / "engineering_knowledge_verifier"


def _to_plain_data(value: Any) -> Any:
    if is_dataclass(value):
        return {key: _to_plain_data(item) for key, item in asdict(value).items()}
    if isinstance(value, list):
        return [_to_plain_data(item) for item in value]
    if isinstance(value, dict):
        return {key: _to_plain_data(item) for key, item in value.items()}
    return value


def render_packet_json(packet: Any) -> str:
    return json.dumps(_to_plain_data(packet), indent=2, ensure_ascii=False, sort_keys=True)


def build_verifier_prompt_bundle(packet: Any) -> dict[str, str]:
    system_prompt = (PROMPT_DIR / "verifier_system_prompt.md").read_text(encoding="utf-8").strip()
    task_template = (PROMPT_DIR / "verifier_task_prompt.md").read_text(encoding="utf-8")
    task_prompt = task_template.replace("{{PACKET_JSON}}", render_packet_json(packet)).strip()
    return {
        "system_prompt": system_prompt,
        "task_prompt": task_prompt,
    }
