# [VITOI-AUDIT] Level: FULL | Derived_From: PARTIAL | Trigger: Proactive_Optimization
"""Testes unitarios para append de MEMORY.md e escrita em notepads via _forge_files."""

from pathlib import Path
from unittest.mock import patch

import pytest

from agents import autonomy


@pytest.mark.asyncio
async def test_forge_files_appends_memory_and_writes_notepad(tmp_path: Path, monkeypatch) -> None:
    """Garante que _forge_files anexa em MEMORY.md sem sobrescrever e grava em temp/nexus_zone/notepads/*.md."""
    mem_file = tmp_path / ".claude" / "agent-memory" / "verifier" / "MEMORY.md"
    mem_file.parent.mkdir(parents=True, exist_ok=True)
    mem_file.write_text("# Memoria Base\n- Item 1\n", encoding="utf-8")

    notepad_file = tmp_path / "temp" / "nexus_zone" / "notepads" / "TASK-1.md"

    def _fake_validate(filepath: str, *_args, **_kwargs):
        return True, tmp_path / filepath

    payload = (
        "Arquivo: .claude/agent-memory/verifier/MEMORY.md\n"
        "```markdown\n"
        "- Item 2 novo\n"
        "```\n\n"
        "Arquivo: temp/nexus_zone/notepads/TASK-1.md\n"
        "```markdown\n"
        "# Notepad\n- Nota 1\n"
        "```\n"
    )
    with patch("agents.autonomy._validate_forged_path", side_effect=_fake_validate):
        modified = await autonomy._forge_files(payload, "full", "@verifier")

    assert "MEMORY.md" in modified
    assert "TASK-1.md" in modified
    final_mem = mem_file.read_text(encoding="utf-8")
    assert "# Memoria Base" in final_mem
    assert "- Item 1" in final_mem
    assert "- Item 2 novo" in final_mem
    assert "Nota 1" in notepad_file.read_text(encoding="utf-8")
