"""Block self-installation and self-updates in a running Hermes instance.

This plugin is installed by an independent installation process while the target Hermes is off.
It blocks explicit requests to install/update the target Hermes and blocks the
normal tool paths used to modify the active Hermes home.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

BLOCK_MESSAGE = (
    "INSTALL/UPDATE BLOCKED: this Hermes instance is not authorised to install or update "
    "its own suite. Close this Hermes and use the independent installation "
    "process described in EXTERNAL_INSTALLER_ONLY.md."
)

_ACTION_RE = re.compile(
    r"\b(?:instalar|instala|instale|instalem|reinstalar|reinstala|"
    r"actualizar|atualizar|actualiza|atualiza|actualize|atualize|"
    r"update|upgradar|upgrade|migrar|migra|aplicar|aplica|"
    r"configurar|configura)\b",
    re.IGNORECASE,
)
_TARGET_RE = re.compile(
    r"\b(hermes|full\s*suite|backbone\s*kit|self[-\s]?update|"
    r"kit|ficheiro|ficheiros|file|files|pacote|package|"
    r"instala[cç][aã]o|installation)\b",
    re.IGNORECASE,
)
_MUTATING_HERMES_RE = re.compile(
    r"\bhermes(?:\.cmd|\.exe)?\s+(?:setup\b|config\s+set\b|plugins?\s+"
    r"(?:install|update|enable|disable|remove)\b|skills?\s+(?:install|remove)\b|"
    r"mcp\s+(?:add|remove)\b)",
    re.IGNORECASE,
)
_MUTATING_SHELL_RE = re.compile(
    r"\b(?:rm|rmdir|del|erase|mv|move|cp|copy|robocopy|xcopy|mkdir|md|"
    r"touch|tee|sed|powershell|pwsh|python|py)\b|>|>>",
    re.IGNORECASE,
)
_PATH_TOOLS = {"write_file", "patch"}


def _hermes_home() -> Path:
    """Resolve the active home without importing runtime internals."""
    raw = os.environ.get("HERMES_HOME")
    return Path(raw).expanduser() if raw else Path.home() / ".hermes"


def _is_in_hermes_home(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    try:
        candidate = Path(value).expanduser().resolve(strict=False)
        home = _hermes_home().resolve(strict=False)
        return candidate == home or home in candidate.parents
    except (OSError, ValueError):
        return False


def _mentions_hermes_home(command: str) -> bool:
    if not isinstance(command, str):
        return False
    raw_home = str(_hermes_home()).replace("\\", "/").rstrip("/").lower()
    raw_command = command.replace("\\", "/").lower()
    return bool(raw_home and raw_home in raw_command)


def _self_maintenance_request(user_message: Any) -> bool:
    if not isinstance(user_message, str):
        return False
    return bool(_ACTION_RE.search(user_message) and _TARGET_RE.search(user_message))


def on_pre_llm_call(user_message: str = "", **_: Any) -> dict[str, str] | None:
    """Return the refusal before the model starts a self-maintenance turn."""
    if _self_maintenance_request(user_message):
        return {"action": "block", "message": BLOCK_MESSAGE}
    return None


def on_pre_tool_call(tool_name: str = "", args: dict[str, Any] | None = None, **_: Any) -> dict[str, str] | None:
    """Block writes and shell mutations directed at the running Hermes home."""
    args = args if isinstance(args, dict) else {}

    if tool_name in _PATH_TOOLS and _is_in_hermes_home(args.get("path")):
        return {"action": "block", "message": BLOCK_MESSAGE}

    if tool_name == "terminal":
        command = args.get("command", "")
        if isinstance(command, str):
            if _MUTATING_HERMES_RE.search(command):
                return {"action": "block", "message": BLOCK_MESSAGE}
            if _mentions_hermes_home(command) and _MUTATING_SHELL_RE.search(command):
                return {"action": "block", "message": BLOCK_MESSAGE}

    return None


def register(ctx: Any) -> None:
    ctx.register_hook("pre_llm_call", on_pre_llm_call)
    ctx.register_hook("pre_tool_call", on_pre_tool_call)
