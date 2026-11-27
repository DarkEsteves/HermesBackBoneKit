"""HermesBackBoneKit Editor - local desktop editor for kit files."""

from __future__ import annotations

import configparser
import ctypes
import json
import os
import re
import sys
import threading
import time
import traceback
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import webview

if getattr(sys, "frozen", False):
    APP_DIR = Path(sys.executable).resolve().parent
else:
    APP_DIR = Path(__file__).resolve().parent

INI_PATH = APP_DIR / "HermesBackBoneKitEditor.ini"
LOG_DIR = APP_DIR / "Data" / "Logs"
PORT = 4188
TITLE = "HermesBackBoneKit Editor"
APP_VERSION = "1.1.1"
APP_INFO = {
    "name": "HermesBackBoneKit Editor",
    "version": APP_VERSION,
    "user": "Bruno Esteves",
    "email": "JetDrugas@Hotmail.com",
    "github": "DarkEsteves",
    "nick": "DarkAngel",
}
INFO_PATH = APP_DIR / "app_info.json"


def load_info() -> dict[str, Any]:
    """Read editable owner details; fall back to built-in defaults."""
    result = dict(APP_INFO)
    try:
        if INFO_PATH.exists():
            saved = json.loads(INFO_PATH.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                for key in result:
                    if key in saved and isinstance(saved[key], str):
                        result[key] = saved[key]
    except Exception:
        pass
    return result


SUITES_PATH = APP_DIR / "Data" / "suites.json"

FILES: dict[str, tuple[str, str, str, str, str]] = {
    "machine": ("00-Preflight/MACHINE_PROFILE.template.md", "Perfil da máquina", "Machine profile", "file"),
    "soul": ("00-Preflight/SOUL.reference-inspired.template.md", "SOUL.md (final)", "SOUL.md (final)", "spark"),
    "identity": ("00-Preflight/AI_IDENTITY.template.md", "Definição do Agente de IA", "AI agent definition", "user"),
    "agents": ("00-Preflight/AGENTS_INVENTORY.template.md", "Agentes externos", "External agents", "users"),
    "skills": ("02-Skills/SKILL_CATALOG.template.md", "Catálogo de skills", "Skill catalog", "grid"),
    "decisions": ("DECISIONS.md", "Decisões", "Decisions", "check"),
    "state": ("INSTALL_STATE.md", "Estado da instalação", "Installation state", "activity"),
    "readme": ("README.md", "Guia do kit", "Kit guide", "book"),
}

CHOICE_OVERRIDES: dict[str, tuple[str, ...]] = {
    "formalidade": ("Formal", "Neutro / Neutral", "Directo / Direct"),
    "idioma principal": ("Português (PT-PT)", "English", "Outro / Other"),
    "respostas": ("Curta / Short", "Equilibrada / Balanced", "Detalhada / Detailed"),
    "emojis": ("Nunca / Never", "Com moderação / In moderation", "Sempre / Always"),
}

EXCLUSIVE_HINTS: tuple[str, ...] = (
    "escolha rápida", "quick choice", "situação inicial", "starting situation",
    "personalidade", "personality", "formalidade", "formality", "respostas", "answers",
    "emojis", "quando discorda", "when it disagrees", "resultado desejado", "desired soul",
    "nível", "level", "fuso horário", "time zone", "idioma", "language",
    "pasta temporária", "temporary-work folder", "camadas de segurança", "security layers",
    "estrelas", "stars", "prefiro", "prefer", "aprovar", "approve",
    "avançar", "proceed", "decisões da ia", "identity decisions file",
)

MAX_PER_GROUP = 6

CHECK_RE = re.compile(r"^(\s*)- \[([ xX])\]\s?(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FIELD_RE = re.compile(r"^(\s*)-\s+([^:\[\]|]+):\s*(.*)$")

_MUTEX = None
STATE: dict[str, Any] = {"key": "machine", "lines": [], "options": [], "fields": [], "sections": [], "dirty": False}
_LOCK = threading.Lock()


# --- logging ---------------------------------------------------------------
def _log(level: str, message: str) -> None:
    try:
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        day = datetime.now().strftime("%Y-%m-%d")
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with (LOG_DIR / f"{level}_{day}.log").open("a", encoding="utf-8") as fh:
            fh.write(f"{stamp} {level.upper()} {message}\n")
        with (LOG_DIR / f"session_{day}.log").open("a", encoding="utf-8") as fh:
            fh.write(f"{stamp} {level.upper()} {message}\n")
    except Exception:
        pass


def _excepthook(kind, value, tb):
    _log("erro", "".join(traceback.format_exception(kind, value, tb)))


sys.excepthook = _excepthook


# --- parsing ---------------------------------------------------------------
def file_path(key: str) -> Path:
    return APP_DIR / FILES.get(key, FILES["machine"])[0]


def load_file(key: str, fresh: bool = False) -> dict[str, Any]:
    if key not in FILES:
        key = "machine"
    path = file_path(key)
    if fresh or STATE.get("key") != key or not STATE.get("lines"):
        if not path.exists():
            text = f"# {key}\n\nFile not found: {path}\n"
        else:
            text = path.read_text(encoding="utf-8")
    else:
        text = "\n".join(STATE["lines"])

    lines = text.splitlines()
    options: list[dict[str, Any]] = []
    fields: list[dict[str, Any]] = []
    sections: list[dict[str, Any]] = []
    current = {"title": "General", "icon": "file", "items": [], "start": 0, "end": 0}
    sections.append(current)
    group = "General"

    for i, line in enumerate(lines):
        heading = HEADING_RE.match(line)
        if heading and not line.lstrip().startswith("|"):
            current = {"title": heading.group(2).strip(), "icon": "section", "items": [], "start": i, "end": i}
            sections.append(current)
            group = current["title"]
            continue

        check = CHECK_RE.match(line)
        if check:
            indent, mark, label = check.groups()
            label = re.sub(r"[`*]", "", label.strip())
            exclusive = any(h in group.lower() for h in EXCLUSIVE_HINTS)
            options.append({"idx": i, "label": label, "checked": mark.lower() == "x",
                            "group": group, "exclusive": exclusive})
            current["items"].append({"kind": "check", "idx": i})
            current["end"] = i
            continue

        field = FIELD_RE.match(line)
        if field and not line.lstrip().startswith("|"):
            label = re.sub(r"[`*]", "", field.group(2).strip())
            value = field.group(3).strip()
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if CHECK_RE.match(nxt) and nxt.startswith(field.group(1) + "  ") and not value:
                group = label
                continue
            if len(label) > 120 or label.startswith("**"):
                continue
            choices: list[str] = []
            lowered = label.lower()
            for needle, options_list in CHOICE_OVERRIDES.items():
                if needle in lowered:
                    choices = list(options_list)
                    break
            if not choices:
                bracket = re.search(r"\[([^\]]+)\]", value)
                if bracket:
                    choices = [c.strip() for c in bracket.group(1).split("/") if c.strip()]
            if len(choices) < 2:
                choices = []
            fields.append({"idx": i, "label": label, "value": value, "choices": choices})
            current["items"].append({"kind": "field", "idx": i})
            current["end"] = i

    STATE.update({"key": key, "lines": lines, "options": options, "fields": fields, "sections": sections, "dirty": False})
    return payload()


def payload() -> dict[str, Any]:
    option_map = {o["idx"]: o for o in STATE["options"]}
    sections = []
    for section in STATE["sections"]:
        if not section["items"]:
            continue
        view = dict(section)
        view["exclusive"] = any(
            option_map.get(item["idx"], {}).get("exclusive", False)
            for item in section["items"] if item["kind"] == "check"
        )
        sections.append(view)
    return {
        "file": STATE["key"],
        "path": str(file_path(STATE["key"])),
        "sections": sections,
        "options": STATE["options"],
        "fields": STATE["fields"],
        "progress": {"checked": sum(1 for o in STATE["options"] if o["checked"]), "total": len(STATE["options"])},
        "warnings": warnings(),
        "dirty": STATE["dirty"],
    }


def by_index(kind: str, idx: int) -> dict[str, Any] | None:
    pool = STATE["options"] if kind == "check" else STATE["fields"]
    return next((item for item in pool if item["idx"] == idx), None)


def set_check(idx: int, checked: bool) -> dict[str, Any]:
    lines = STATE["lines"]
    m = CHECK_RE.match(lines[idx])
    if not m:
        raise ValueError("not a checkbox line")
    indent, _mark, label = m.groups()
    lines[idx] = f"{indent}- [{'x' if checked else ' '}] {label}"
    item = by_index("check", idx)
    if item:
        item["checked"] = checked

    quick = next(
        (o for o in STATE["options"] if "tradução pt-pt" in o["label"].lower() or "translation only" in o["label"].lower()),
        None,
    )
    if quick:
        if checked and quick["idx"] == idx:
            for other in STATE["options"]:
                if other["idx"] != idx and other["checked"]:
                    om = CHECK_RE.match(lines[other["idx"]])
                    if om:
                        oi, _om, ol = om.groups()
                        lines[other["idx"]] = f"{oi}- [ ] {ol}"
                    other["checked"] = False
        elif checked and quick["checked"]:
            qm = CHECK_RE.match(lines[quick["idx"]])
            if qm:
                qi, _qm, ql = qm.groups()
                lines[quick["idx"]] = f"{qi}- [ ] {ql}"
            quick["checked"] = False

    if checked and item and item.get("exclusive"):
        for other in STATE["options"]:
            if other["idx"] != idx and other["checked"] and other.get("group") == item.get("group"):
                om = CHECK_RE.match(lines[other["idx"]])
                if om:
                    oi, _om, ol = om.groups()
                    lines[other["idx"]] = f"{oi}- [ ] {ol}"
                other["checked"] = False
    elif checked and item:
        same_group = [o for o in STATE["options"] if o["idx"] != idx and o["checked"]
                      and o.get("group") == item.get("group")]
        if len(same_group) >= MAX_PER_GROUP:
            lines[idx] = f"{re.match(r'^(\s*)', lines[idx]).group(1)}- [ ] {label}"
            item["checked"] = False
            raise ValueError(f"Group limit reached ({MAX_PER_GROUP}). Untick another option first.")

    STATE["dirty"] = True
    return {"ok": True, "idx": idx, "checked": checked}


def set_field(idx: int, value: str) -> dict[str, Any]:
    lines = STATE["lines"]
    m = FIELD_RE.match(lines[idx])
    if not m:
        raise ValueError("not a field line")
    indent, label, _old = m.groups()
    lines[idx] = f"{indent}- {label}: {value}".rstrip()
    item = by_index("field", idx)
    if item:
        item["value"] = value
    STATE["dirty"] = True
    return {"ok": True, "idx": idx, "value": value}


def set_raw(text: str) -> dict[str, Any]:
    STATE["lines"] = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    STATE["dirty"] = True
    return {"ok": True, "lines": len(STATE["lines"])}


def save_file(target: str | None = None) -> dict[str, Any]:
    key = target if target in FILES else STATE["key"]
    path = file_path(key)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.with_suffix(path.suffix + ".bak").write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    path.write_text("\n".join(STATE["lines"]) + "\n", encoding="utf-8")
    STATE["dirty"] = False
    _log("info", f"guardado {path}")
    return {"ok": True, "path": str(path), "file": key}


def warnings() -> list[str]:
    result: list[str] = []
    checked = [o for o in STATE["options"] if o["checked"]]
    labels = [o["label"].lower() for o in checked]
    quick = any("só tradução pt-pt" in x or "translation only" in x for x in labels)
    have = any("já tenho hermes" in x or "i already have hermes" in x for x in labels)
    fresh = any("ainda não tenho hermes" in x or "i do not have hermes" in x for x in labels)
    if quick and len(checked) > 1:
        result.append("Quick translation is exclusive: untick every other option.")
    if have and fresh:
        result.append("Pick only one starting situation: existing Hermes or fresh install.")
    return result


def file_list() -> list[dict[str, Any]]:
    out = []
    for key, (_rel, pt, en, icon) in FILES.items():
        out.append({"key": key, "pt": pt, "en": en, "icon": icon, "exists": file_path(key).exists()})
    return out


def _load_suite_records() -> list[dict[str, Any]]:
    try:
        if SUITES_PATH.exists():
            data = json.loads(SUITES_PATH.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return [x for x in data if isinstance(x, dict)]
    except Exception:
        pass
    return []


def detect_suites() -> list[dict[str, Any]]:
    """Report previously recorded suites and active Hermes installations."""
    records = _load_suite_records()
    seen = {str(r.get("path", "")).lower() for r in records}

    def add(name: str, path: Path, source: str, version: str = "") -> None:
        key = str(path).lower()
        if key not in seen:
            records.append({"name": name, "path": str(path), "source": source,
                            "version": version, "detected": datetime.now().strftime("%Y-%m-%d")})
            seen.add(key)

    env_home = os.environ.get("HERMES_HOME", "").strip()
    if env_home:
        p = Path(env_home)
        if p.exists():
            add("Hermes (HERMES_HOME)", p, "environment")
    default_home = Path.home() / ".hermes"
    if default_home.exists():
        add("Hermes (default)", default_home, "default path")
    state = APP_DIR / "INSTALL_STATE.md"
    if state.exists():
        text = state.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^-\s+`HERMES_HOME` activo / Active `HERMES_HOME`:\s*(.+)$", text, re.M)
        if m and m.group(1).strip():
            p = Path(m.group(1).strip())
            if p.exists():
                add("HermesBackBoneKit", p, "INSTALL_STATE.md", APP_VERSION)
    return records


def register_suite(name: str, path: str, version: str = "") -> dict[str, Any]:
    records = detect_suites()
    record = {"name": name or "HermesBackBoneKit", "path": path, "version": version or APP_VERSION,
              "source": "registered", "detected": datetime.now().strftime("%Y-%m-%d")}
    if not any(r.get("path", "").lower() == path.lower() and r.get("source") == "registered" for r in records):
        records.append(record)
    SUITES_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUITES_PATH.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"ok": True, "record": record, "count": len(records)}


# --- HTTP ------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    def _json(self, code: int, obj: Any) -> None:
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> dict[str, Any]:
        raw = self.rfile.read(int(self.headers.get("Content-Length", "0")))
        return json.loads(raw.decode("utf-8")) if raw else {}

    def do_OPTIONS(self):
        self._json(200, {"ok": True})

    def do_GET(self):
        try:
            path = self.path.split("?")[0].rstrip("/") or "/"
            if path == "/api/health":
                self._json(200, {"status": "ok", "port": PORT, "file": STATE["key"]})
            elif path == "/api/files":
                self._json(200, {"files": file_list(), "current": STATE["key"]})
            elif path == "/api/info":
                self._json(200, load_info())
            elif path == "/api/suites":
                self._json(200, {"suites": detect_suites(), "path": str(SUITES_PATH)})
            elif path == "/api/profile":
                with _LOCK:
                    data = payload()
                self._json(200, data)
            elif path == "/api/raw":
                self._json(200, {"text": "\n".join(STATE["lines"])})
            else:
                self._json(404, {"error": "not found"})
        except Exception as exc:
            _log("erro", f"GET {self.path}: {traceback.format_exc()}")
            try:
                self._json(500, {"error": str(exc)})
            except Exception:
                pass

    def do_POST(self):
        try:
            path = self.path.split("?")[0].rstrip("/")
            data = self._body()
            with _LOCK:
                if path == "/api/toggle":
                    result = set_check(int(data["idx"]), bool(data["checked"]))
                elif path == "/api/field":
                    result = set_field(int(data["idx"]), str(data.get("value", "")))
                elif path == "/api/raw":
                    result = set_raw(str(data.get("text", "")))
                elif path == "/api/file":
                    result = load_file(str(data.get("key", "machine")), fresh=True)
                elif path == "/api/suites/register":
                    result = register_suite(
                        str(data.get("name", "")), str(data.get("path", "")), str(data.get("version", ""))
                    )
                elif path == "/api/save":
                    result = save_file(data.get("file"))
                else:
                    self._json(404, {"error": "not found"})
                    return
            self._json(200, result)
        except Exception as exc:
            _log("erro", f"POST {self.path}: {traceback.format_exc()}")
            try:
                self._json(500, {"error": str(exc)})
            except Exception:
                pass

    def log_message(self, *args):
        pass


def serve() -> None:
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


# --- window ----------------------------------------------------------------
def load_geometry() -> dict[str, Any]:
    cfg = configparser.ConfigParser()
    result = {"x": 80, "y": 60, "w": 1360, "h": 860, "maximized": False}
    try:
        if INI_PATH.exists():
            cfg.read(INI_PATH, encoding="utf-8")
            if cfg.has_section("window"):
                for key in ("x", "y", "w", "h"):
                    result[key] = cfg.getint("window", key, fallback=result[key])
                result["maximized"] = cfg.getboolean("window", "maximized", fallback=False)
    except Exception:
        pass
    try:
        user32 = ctypes.WinDLL("user32")
        sw, sh = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
        result["x"] = max(0, min(int(result["x"]), max(0, sw - 200)))
        result["y"] = max(0, min(int(result["y"]), max(0, sh - 200)))
        result["w"] = max(900, min(int(result["w"]), sw))
        result["h"] = max(600, min(int(result["h"]), sh))
    except Exception:
        pass
    return result


def save_geometry(win: Any) -> None:
    try:
        cfg = configparser.ConfigParser()
        cfg["window"] = {
            "x": str(int(win.x)), "y": str(int(win.y)),
            "w": str(int(win.width)), "h": str(int(win.height)),
            "maximized": "1" if win.maximized else "0",
        }
        with INI_PATH.open("w", encoding="utf-8") as fh:
            cfg.write(fh)
    except Exception:
        pass


def single_instance() -> bool:
    global _MUTEX
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_bool, ctypes.c_wchar_p]
        kernel32.CreateMutexW.restype = ctypes.c_void_p
        _MUTEX = kernel32.CreateMutexW(None, False, "HermesBackBoneKitEditor_SingleInstance")
        if ctypes.get_last_error() == 183:
            ctypes.WinDLL("user32").MessageBoxW(None, "HermesBackBoneKit Editor is already running.", TITLE, 0x40)
            return False
    except Exception:
        pass
    return True


# --- frontend --------------------------------------------------------------
HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HermesBackBoneKit Editor</title>
<style>
:root{--bg:#0B0D10;--panel:#12161C;--panel2:#171C24;--line:#262C36;--text:#E6E8EC;
 --muted:#8A94A6;--accent:#C87F6B;--blue:#5B9BFF;--warn:#E0B36B}
body.light{--bg:#F2F3F5;--panel:#FFFFFF;--panel2:#F7F8FA;--line:#D9DDE3;--text:#1E242C;
 --muted:#5D6875;--accent:#A8563F;--blue:#2F6FD0;--warn:#9A6B18}
.editor{--ebg:#1E1E1E;--etx:#D4D4D4;--egut:#2B2B2B;--eh:#569CD6;--ec:#6A9955;--etag:#C586C0;--eline:#3C3C3C}
.editor.ed-light{--ebg:#FAFAFA;--etx:#24292E;--egut:#ECEEF0;--eh:#0550AE;--ec:#0A7A38;--etag:#8250DF;--eline:#DFE2E6}
.editor{display:flex;flex-direction:column;gap:10px;border:1px solid var(--line);border-radius:9px;background:var(--panel);padding:12px}
.edhead{display:flex;align-items:center;gap:10px;padding:2px 4px 10px;border-bottom:1px solid var(--line)}
.edhead b{font-size:13px;font-weight:600}
.edhead .grow{flex:1}
.edbody{display:flex;border-radius:7px;overflow:hidden;border:1px solid var(--eline);background:var(--ebg);height:66vh}
.gut{width:52px;flex:0 0 52px;background:var(--egut);color:var(--muted);font:12px/20px Consolas,monospace;
 padding:12px 8px 12px 0;text-align:right;overflow:hidden;user-select:none;white-space:pre}
.edstack{position:relative;flex:1;min-width:0;overflow:hidden}
.edstack pre,.edstack textarea{margin:0;padding:12px 14px;font:13px/20px Consolas,monospace;white-space:pre;tab-size:2}
.edstack pre{position:absolute;inset:0;overflow:hidden;color:var(--etx);pointer-events:none}
.edstack textarea{position:absolute;inset:0;width:100%;height:100%;border:0;resize:none;outline:0;
 background:transparent;color:transparent;caret-color:var(--etx);overflow:auto;z-index:1}
.edstack textarea::selection{background:rgba(86,156,214,.35)}
.h-head{color:var(--eh)}.h-com{color:var(--ec)}.h-tag{color:var(--etag)}.h-bold{color:var(--eh);font-weight:600}
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:var(--bg);color:var(--text);font:14px/1.5 "Segoe UI",system-ui,sans-serif}
button,input,textarea{font:inherit;color:inherit}
button{cursor:pointer}
.app{display:grid;grid-template-columns:262px 1fr;height:100vh}
.side{border-right:1px solid var(--line);background:var(--panel);padding:20px 16px;
 display:flex;flex-direction:column;gap:16px;overflow:auto}
.brand{display:flex;gap:10px;align-items:center;color:var(--accent);font-size:14px;
 letter-spacing:.14em;text-transform:uppercase}
.brand small{display:block;letter-spacing:.04em;text-transform:none;color:var(--muted);font-size:12px;margin-top:3px}
.grp{font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);padding:0 8px}
.progress{border:1px solid var(--line);border-radius:8px;padding:11px 12px;background:var(--panel2)}
.progress b{font-size:23px;font-weight:600}
.progress span{color:var(--muted);font-size:12px}
.bar{height:4px;background:var(--line);border-radius:4px;margin-top:9px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent);width:0;transition:width .2s}
.list{display:flex;flex-direction:column;gap:2px}
.list button{display:flex;gap:9px;align-items:center;width:100%;border:1px solid transparent;
 background:none;text-align:left;padding:8px 9px;border-radius:6px;color:var(--muted);font-size:13px}
.list button:hover{background:var(--panel2);color:var(--text)}
.list button.on{border-color:var(--line);background:var(--panel2);color:var(--text)}
.list button svg{flex:0 0 16px;opacity:.85}
.main{display:flex;flex-direction:column;min-width:0;overflow:auto;overflow-x:hidden}
.top{display:flex;align-items:center;gap:12px;padding:18px 26px 14px;border-bottom:1px solid var(--line);
 position:sticky;top:0;background:var(--bg);z-index:2}
h1{font-size:29px;line-height:1.1;margin:0;letter-spacing:-.02em;font-weight:600}
.sub{color:var(--muted);font-size:12px;margin-top:4px;overflow:hidden;text-overflow:ellipsis;max-width:520px}
.grow{flex:1}
.seg{display:flex;border:1px solid var(--line);border-radius:7px;overflow:hidden}
.seg button{border:0;background:none;padding:8px 12px;font-size:12px;color:var(--muted);white-space:nowrap}
.seg button.on{background:var(--panel2);color:var(--text)}
.search{display:flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:7px;padding:7px 10px;background:var(--panel)}
.search input{border:0;background:none;outline:0;width:170px}
.primary{border:1px solid var(--accent);background:var(--accent);color:#14181E;font-weight:600;padding:9px 16px;border-radius:7px;display:flex;gap:7px;align-items:center}
.primary:hover{filter:brightness(1.08)}
.warnbar{margin:14px 26px 0;border:1px solid var(--warn);border-radius:7px;padding:10px 14px;color:var(--warn);background:rgba(224,179,107,.07);font-size:13px}
.content{padding:20px 26px 60px;display:flex;flex-direction:column;gap:20px}
section{border:1px solid var(--line);border-radius:9px;background:var(--panel);overflow:hidden}
section h2{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin:0;
 padding:12px 16px;border-bottom:1px solid var(--line);background:var(--panel2);display:flex;gap:8px;align-items:center}
.row{display:flex;gap:12px;align-items:flex-start;padding:9px 16px;border-bottom:1px solid var(--line)}
.row:last-child{border-bottom:0}
.row:hover{background:rgba(91,155,255,.04)}
.check{flex:0 0 18px;width:18px;height:18px;border:1px solid var(--muted);border-radius:4px;background:none;padding:0;margin-top:2px;position:relative}
.check[aria-checked="true"]{background:var(--accent);border-color:var(--accent)}
.check[aria-checked="true"]::after{content:"";position:absolute;left:5px;top:2px;width:5px;height:10px;border:solid #14181E;border-width:0 2px 2px 0;transform:rotate(45deg)}
.check:focus-visible,.field input:focus-visible,textarea:focus-visible,button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.label{flex:1;min-width:0;color:var(--text);font-size:13px;overflow-wrap:anywhere}
.field{display:flex;gap:12px;align-items:baseline;padding:9px 16px;border-bottom:1px solid var(--line)}
.field:last-child{border-bottom:0}
.field label{flex:0 0 36%;color:var(--muted);font-size:13px;overflow-wrap:anywhere}
.field input{flex:1;border:1px solid var(--line);background:var(--bg);border-radius:6px;padding:7px 10px;outline:0}
.field input:focus{border-color:var(--blue)}
.choices{display:flex;flex-wrap:wrap;gap:7px;padding:2px 0}
.choices button{border:1px solid var(--line);background:var(--bg);border-radius:6px;padding:6px 11px;font-size:12px;color:var(--muted)}
.choices button:hover{border-color:var(--accent);color:var(--text)}
.choices button.on{border-color:var(--accent);background:rgba(200,127,107,.14);color:var(--text)}
.raw{display:flex;flex-direction:column;gap:12px}
.raw textarea{width:100%;min-height:62vh;background:var(--panel);border:1px solid var(--line);border-radius:8px;
 padding:16px;font:13px/1.6 Consolas,monospace;resize:vertical;outline:0}
.raw textarea:focus{border-color:var(--blue)}
.toast{position:fixed;right:22px;bottom:22px;border:1px solid var(--ok,#7BC49B);background:var(--panel);
 color:var(--ok,#7BC49B);padding:11px 16px;border-radius:7px;opacity:0;transform:translateY(8px);transition:.2s;pointer-events:none}
.toast.show{opacity:1;transform:none}
.empty{padding:36px;color:var(--muted);text-align:center}
.iconbtn{border:1px solid var(--line);background:var(--panel);border-radius:7px;padding:8px 10px;display:flex;align-items:center}
.iconbtn:hover{border-color:var(--accent)}
.modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.55);align-items:center;justify-content:center;z-index:9;padding:20px}
.modal.show{display:flex}
.mbox{width:min(660px,92vw);max-height:86vh;overflow:auto;border:1px solid var(--line);border-radius:10px;background:var(--panel);padding:24px}
.mbox h2{margin:0 0 6px;font-size:22px;letter-spacing:-.01em}
.mbox h3{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:22px 0 8px}
.kv{display:grid;grid-template-columns:130px 1fr;gap:6px 12px;font-size:13px}
.kv span:nth-child(odd){color:var(--muted)}
.slist{display:flex;flex-direction:column;gap:8px}
.sitem{border:1px solid var(--line);border-radius:7px;padding:10px 12px;font-size:13px}
.sitem small{display:block;color:var(--muted);font-size:12px;margin-top:3px;overflow-wrap:anywhere}
.mclose{margin-top:20px;border:1px solid var(--line);background:var(--panel2);border-radius:7px;padding:8px 14px}
.mreg{margin-top:10px;border:1px solid var(--accent);background:transparent;color:var(--accent);border-radius:7px;padding:8px 14px}
</style>
</head>
<body>
<div class="app">
 <aside class="side">
  <div class="brand"><span id="brandico"></span><span>HermesBackBoneKit<small id="brandsub">Kit file editor</small></span></div>
  <div class="progress"><b id="pct">0%</b> <span id="cnt">0 / 0 answered</span><div class="bar"><i id="bar"></i></div></div>
  <div class="grp" id="fileslabel">Files</div>
  <div class="list" id="files"></div>
  <div class="grp" id="secslabel">Sections</div>
  <div class="list" id="nav"></div>
  <div class="grp" id="viewslabel">Views</div>
  <div class="list"><button id="edbtn"></button><button id="rawbtn"></button></div>
 </aside>
 <div class="main">
  <header class="top">
   <div><h1 id="h1">Machine profile</h1><div class="sub" id="path"></div></div>
   <div class="grow"></div>
   <div class="seg" id="langseg"><button data-l="en">EN</button><button data-l="pt">PT</button></div>
   <div class="seg" id="appseg"><button data-t="dark" aria-label="Dark"></button><button data-t="light" aria-label="Light"></button></div>
   <button class="iconbtn" id="infobtn" aria-label="Info"></button>
   <div class="search"><input id="q" placeholder="Search options" aria-label="Search options"></div>
   <button class="primary" id="save"></button>
  </header>
  <div id="warnings"></div>
  <div class="content" id="content"><div class="empty">Loading...</div></div>
 </div>
</div>
<div class="modal" id="modal"><div class="mbox" id="mbox"></div></div>
<div class="toast" id="toast"></div>
<script>
const API='http://127.0.0.1:__PORT__';
let data=null, files=[], activeSection=null, rawMode=false, codeMode=false;
let appTheme='__APP_THEME__', edTheme='__ED_THEME__';
const PATH={
 file:'M3 5h12l4 4v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM15 5v5h4M7 13h10M7 17h7',
 spark:'M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z',
 user:'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM5 20c0-3.3 3.1-5 7-5s7 1.7 7 5',
 users:'M9 12a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 19c0-2.8 2.7-4 6-4s6 1.2 6 4M16 11a3 3 0 1 0 0-6M17 15c2.4.3 4 1.6 4 4',
 grid:'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
 check:'M5 12l4 4L19 6',
 activity:'M3 12h4l3-8 4 16 3-8h4',
 book:'M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2V5zM6 17h12',
 section:'M4 6h16M4 12h16M4 18h10',
 text:'M4 6h16M4 12h16M4 18h12',
 save:'M5 4h11l3 3v13H5zM8 4v6h8V4M8 20v-6h8v6',
 code:'M9 7l-5 5 5 5M15 7l5 5-5 5',
 moon:'M20 14a8 8 0 1 1-9-9 7 7 0 0 0 9 9z',
 sun:'M12 5v2M12 17v2M5 12h2M17 12h2M7 7l1.5 1.5M15.5 15.5L17 17M17 7l-1.5 1.5M8.5 15.5L7 17M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
 info:'M12 16v-4M12 8h.01M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z'};
function ico(n,s){s=s||16;return '<svg width="'+s+'" height="'+s+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="'+(PATH[n]||PATH.file)+'"/></svg>';}
const I18N={
 en:{brand:'Kit file editor',files:'Files',sections:'Sections',views:'Views',raw:'Raw text',edit:'Edit text',
   editor:'Code editor',dark:'Dark',light:'Light',info:'Info',about:'About',owner:'Owner',previous:'Previous suites',
   none:'None detected',register:'Register this installation',close:'Close',registered:'Registered',
   editfile:'Editable in app_info.json next to the executable.',
   editorNote:'Raw file text. The app language does not translate this content.',
   search:'Search options',save:'Save',answered:'answered',loading:'Loading...',empty:'No matching options.',saved:'Saved:',
   rules:'Rules and SOUL: choose a file in the sidebar, or use Raw text to edit any file.',
   'Quick translation is exclusive: untick every other option.':'Quick translation is exclusive: untick every other option.',
   'Pick only one starting situation: existing Hermes or fresh install.':'Pick only one starting situation: existing Hermes or fresh install.'},
 pt:{brand:'Editor de ficheiros do kit',files:'Ficheiros',sections:'Secções',views:'Vistas',raw:'Texto livre',edit:'Editar texto',
   editor:'Editor de código',dark:'Escuro',light:'Claro',info:'Info',about:'Sobre',owner:'Responsável',previous:'Suítes anteriores',
   none:'Nenhuma detetada',register:'Registar esta instalação',close:'Fechar',registered:'Registada',
   editfile:'Editável em app_info.json ao lado do executável.',
   editorNote:'Texto original do ficheiro. O idioma da app não traduz este conteúdo.',
   search:'Pesquisar opções',save:'Guardar',answered:'respondidas',loading:'A carregar...',empty:'Sem opções correspondentes.',saved:'Guardado:',
   rules:'Regras e SOUL: escolhe um ficheiro na barra lateral ou usa Texto livre para editar qualquer ficheiro.',
   'Quick translation is exclusive: untick every other option.':'A tradução rápida é exclusiva: desmarca todas as outras opções.',
   'Pick only one starting situation: existing Hermes or fresh install.':'Escolhe apenas uma situação inicial: Hermes existente ou instalação nova.'}
};
let lang='__DEFAULT_LANG__';
try{const saved=localStorage.getItem('hbk_lang');if('__ENV_ACTIVE__'!=='1'&&saved)lang=saved;}catch(e){}
try{appTheme=localStorage.getItem('hbk_app_theme')||appTheme;edTheme=localStorage.getItem('hbk_ed_theme')||edTheme;}catch(e){}
function t(k){return (I18N[lang]&&I18N[lang][k])||I18N.en[k]||k;}
function applyTheme(){
 document.body.classList.toggle('light',appTheme==='light');
 document.querySelectorAll('#appseg button').forEach(b=>{
   b.innerHTML=ico(b.dataset.t==='light'?'sun':'moon',15);
   b.title=b.dataset.t==='light'?t('light'):t('dark');
   b.classList.toggle('on',b.dataset.t===appTheme);
 });
}
function hl(text){
 const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 return text.split('\n').map(line=>{
   let s=esc(line);
   if(/^\s*#/.test(line))s='<span class="h-head">'+s+'</span>';
   else if(/^\s*<!--/.test(line))s='<span class="h-com">'+s+'</span>';
   s=s.replace(/\[[^\]]+\]/g,m=>'<span class="h-tag">'+m+'</span>');
   s=s.replace(/\*\*[^*]+\*\*/g,m=>'<span class="h-bold">'+m+'</span>');
   return s;
 }).join('\n');
}
function disp(label){const s=String(label);const p=s.split(' / ');if(p.length<2){if(lang==='en'){if(s.startsWith('Opção rápida'))return 'Quick option — PT-PT translation only: I already have Hermes and only want the European Portuguese interface. Follow 03-Translation-Only/TRANSLATION_ONLY.md. It installs no skills, MCPs, plugins, extra memory or guard; it changes nothing else.';if(s.startsWith('Já sei qual é'))return 'I already know it:';}return label;}return lang==='en'?p[p.length-1]:p[0];}
window.onerror=function(m){document.title='JSERR '+m;};
async function api(path,opts={},retry=0){
 try{const r=await fetch(API+path,{cache:'no-store',...opts});if(!r.ok)throw new Error('HTTP '+r.status);return await r.json();}
 catch(e){if(retry<5){await new Promise(r=>setTimeout(r,1000*(retry+1)));return api(path,opts,retry+1);}throw e;}
}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function toast(msg){const e=document.getElementById('toast');e.textContent=msg;e.classList.add('show');clearTimeout(window.__tt);window.__tt=setTimeout(()=>e.classList.remove('show'),2200);}
function fileLabel(key){const f=files.find(x=>x.key===key);return f?(lang==='pt'?f.pt:f.en):t('rules').split(':')[0];}
function applyChrome(){
 document.getElementById('brandsub').textContent=t('brand');
 document.getElementById('brandico').innerHTML=ico('spark',18);
 document.getElementById('fileslabel').textContent=t('files');
 document.getElementById('secslabel').textContent=t('sections');
 document.getElementById('viewslabel').textContent=t('views');
 document.getElementById('h1').textContent=data?fileLabel(data.file):t('rules').split(':')[0];
 document.getElementById('save').innerHTML=ico('save',15)+'<span>'+t('save')+'</span>';
 document.getElementById('edbtn').innerHTML=ico('code')+'<span>'+t('editor')+'</span>';
 document.getElementById('infobtn').innerHTML=ico('info',17);
 document.getElementById('rawbtn').innerHTML=ico('text')+'<span>'+t('raw')+'</span>';
 document.getElementById('edbtn').classList.toggle('on',codeMode);
 document.getElementById('rawbtn').classList.toggle('on',rawMode);
 applyTheme();
 const q=document.getElementById('q');q.placeholder=t('search');q.setAttribute('aria-label',t('search'));
 document.querySelectorAll('#langseg button').forEach(b=>b.classList.toggle('on',b.dataset.l===lang));
 render();
}
function renderFiles(){
 document.getElementById('files').innerHTML=files.map(f=>
  '<button data-key="'+f.key+'" class="'+(data&&data.file===f.key?'on':'')+'" title="'+esc(lang==='pt'?f.pt:f.en)+'">'+
  ico(f.icon)+'<span>'+esc(lang==='pt'?f.pt:f.en)+'</span>'+(f.exists?'':' *')+'</button>').join('');
 document.querySelectorAll('#files button').forEach(b=>b.onclick=async()=>{
  try{data=await api('/api/file',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({key:b.dataset.key})});
   activeSection=null;rawMode=false;codeMode=(b.dataset.key==='soul');applyChrome();}catch(e){toast(e.message);}
 });
}
function render(){
 if(!data)return;
 renderFiles();
 if(codeMode){renderEditor();return;}
 if(rawMode){renderRaw();return;}
 const p=data.progress;
 document.getElementById('pct').textContent=(p.total?Math.round(100*p.checked/p.total):0)+'%';
 document.getElementById('cnt').textContent=p.checked+' / '+p.total+' '+t('answered');
 document.getElementById('bar').style.width=(p.total?100*p.checked/p.total:0)+'%';
 document.getElementById('path').textContent=data.path;
 document.getElementById('warnings').innerHTML=(data.warnings||[]).map(w=>'<div class="warnbar">'+esc(t(w))+'</div>').join('');
 document.getElementById('nav').innerHTML=(data.sections||[]).map((s,i)=>
  '<button data-i="'+i+'" class="'+(activeSection===i?'on':'')+'">'+ico(s.icon||'section')+'<span>'+esc(disp(s.title))+'</span></button>').join('');
 document.querySelectorAll('#nav button').forEach(b=>b.onclick=()=>{
   activeSection=Number(b.dataset.i);render();const el=document.getElementById('sec'+activeSection);if(el)el.scrollIntoView({block:'start'});
 });
 if(rawMode){return;}
 const q=document.getElementById('q').value.trim().toLowerCase();
 const map=new Map();data.options.forEach(o=>map.set('c'+o.idx,o));data.fields.forEach(f=>map.set('f'+f.idx,f));
 const html=(data.sections||[]).map((s,i)=>{
   const rows=s.items.map(it=>{
     const o=it.kind==='check'?map.get('c'+it.idx):map.get('f'+it.idx);
     if(!o)return '';
     if(q&&!o.label.toLowerCase().includes(q))return '';
     if(it.kind==='check')return '<div class="row"><button class="check" role="checkbox" aria-checked="'+(o.checked?'true':'false')+'" data-idx="'+o.idx+'"></button><div class="label">'+esc(disp(o.label))+'</div></div>';
     const fieldLabel='<label>'+esc(disp(o.label))+'</label>';
     if(o.choices&&o.choices.length){
       const btns=o.choices.map(c=>'<button class="choice'+(o.value.toLowerCase().startsWith(c.toLowerCase())?' on':'')+'" data-idx="'+o.idx+'" data-value="'+esc(c)+'">'+esc(disp(c))+'</button>').join('');
       return '<div class="field">'+fieldLabel+'<div class="choices">'+btns+'</div></div>';
     }
     return '<div class="field">'+fieldLabel+'<input class="field-input" data-idx="'+o.idx+'" value="'+esc(o.value)+'"></div>';
   }).join('');
   return rows?'<section id="sec'+i+'"><h2>'+ico(s.icon||'section')+esc(disp(s.title))+(s.exclusive?'<span style="margin-left:auto;color:var(--muted);font-size:11px;letter-spacing:0;text-transform:none">'+esc(disp('Uma só / One only'))+'</span>':'')+'</h2>'+rows+'</section>':'';
 }).join('');
 document.getElementById('content').innerHTML=html||'<div class="empty">'+esc(t('empty'))+'</div>';
 document.querySelectorAll('.check').forEach(b=>b.onclick=async()=>{
   const next=b.getAttribute('aria-checked')!=='true';b.setAttribute('aria-checked',next?'true':'false');
   try{await api('/api/toggle',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({idx:Number(b.dataset.idx),checked:next})});
    data=await api('/api/profile');render();}catch(e){toast(e.message);}
 });
 document.querySelectorAll('.choice').forEach(b=>b.onclick=async()=>{
   try{await api('/api/field',{method:'POST',headers:{'Content-Type':'application/json'},
     body:JSON.stringify({idx:Number(b.dataset.idx),value:b.dataset.value})});
     data=await api('/api/profile');render();}catch(e){toast(e.message);}
 });
 document.querySelectorAll('.field-input').forEach(inp=>inp.onchange=async()=>{
   try{await api('/api/field',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({idx:Number(inp.dataset.idx),value:inp.value})});}
   catch(e){toast(e.message);}
 });
}
async function renderRaw(){try{const r=await api('/api/raw');document.getElementById('content').innerHTML=
 '<div class="raw"><textarea id="rawtext" spellcheck="false">'+esc(r.text)+'</textarea></div>';}catch(e){toast(e.message);}}
async function renderEditor(){
 try{
  const r=await api('/api/raw');
  const lines=r.text.split('\n');
  const gut=lines.map((_,i)=>i+1).join('\n');
  document.getElementById('content').innerHTML=
   '<div class="editor '+(edTheme==='light'?'ed-light':'ed-dark')+'" id="editor">'+
   '<div class="edhead"><b>'+esc(disp(data.file==='soul'?'SOUL / ficheiro':'Ficheiro / File'))+'</b><span class="grow"></span>'+
   '<span style="color:var(--muted);font-size:12px">'+esc(t('editorNote'))+'</span>'+
   '<div class="seg" id="edseg"><button data-t="dark">'+ico('moon',14)+'</button><button data-t="light">'+ico('sun',14)+'</button></div></div>'+
   '<div class="edbody"><div class="gut" id="gut">'+gut+'</div><div class="edstack">'+
   '<pre id="edhl">'+hl(r.text)+' </pre><textarea id="edtext" spellcheck="false" aria-label="File text">'+esc(r.text)+'</textarea>'+
   '</div></div></div>';
  document.querySelectorAll('#edseg button').forEach(b=>{
    b.classList.toggle('on',b.dataset.t===edTheme);
    b.onclick=()=>{edTheme=b.dataset.t;try{localStorage.setItem('hbk_ed_theme',edTheme);}catch(e){}renderEditor();};
  });
  const ta=document.getElementById('edtext'),pre=document.getElementById('edhl'),g=document.getElementById('gut');
  ta.onscroll=()=>{pre.scrollTop=ta.scrollTop;pre.scrollLeft=ta.scrollLeft;g.scrollTop=ta.scrollTop;};
  ta.oninput=()=>{pre.innerHTML=hl(ta.value)+' ';const n=ta.value.split('\n').length;
    let s='';for(let i=1;i<=n;i++)s+=i+(i<n?'\n':'');g.textContent=s;};
 }catch(e){toast(e.message);}
}
document.getElementById('rawbtn').onclick=()=>{rawMode=!rawMode;codeMode=false;render();applyChrome();};
document.getElementById('edbtn').onclick=()=>{codeMode=!codeMode;rawMode=false;render();applyChrome();};
document.querySelectorAll('#appseg button').forEach(b=>b.onclick=()=>{
 appTheme=b.dataset.t;try{localStorage.setItem('hbk_app_theme',appTheme);}catch(e){}applyTheme();
});
async function openInfo(){
 try{
  const [info,suites]=await Promise.all([api('/api/info'),api('/api/suites')]);
  const rows=[['Name / Nome',info.name],['Version / Versão',info.version],
    [t('owner'),info.user],['Email',info.email],['GitHub',info.github],['Nick',info.nick]];
  const kv=rows.map(([k,v])=>'<span>'+esc(k)+'</span><span>'+esc(v)+'</span>').join('');
  const list=suites.suites.length?suites.suites.map(s=>
    '<div class="sitem">'+esc(s.name)+(s.version?' v'+esc(s.version):'')+
    '<small>'+esc(s.path)+' · '+esc(s.source||'')+' · '+esc(s.detected||'')+'</small></div>').join('')
    :'<div class="empty">'+esc(t('none'))+'</div>';
  document.getElementById('mbox').innerHTML='<h2>'+esc(info.name)+' v'+esc(info.version)+'</h2>'+
   '<h3>'+esc(t('about'))+'</h3><div class="kv">'+kv+'</div>'+
   '<div style="color:var(--muted);font-size:12px;margin-top:8px">'+esc(t('editfile'))+'</div>'+
   '<h3>'+esc(t('previous'))+'</h3><div class="slist">'+list+'</div>'+
   '<button class="mreg" id="regbtn">'+esc(t('register'))+'</button>'+
   '<button class="mclose" id="closebtn">'+esc(t('close'))+'</button>';
  document.getElementById('modal').classList.add('show');
  document.getElementById('closebtn').onclick=()=>document.getElementById('modal').classList.remove('show');
  document.getElementById('regbtn').onclick=async()=>{
    try{await api('/api/suites/register',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({name:info.name,path:info.github+' / '+info.user,version:info.version})});
      toast(t('registered'));openInfo();}catch(e){toast(e.message);}
  };
 }catch(e){toast(e.message);}
}
document.getElementById('infobtn').onclick=openInfo;
document.getElementById('modal').onclick=(e)=>{if(e.target.id==='modal')document.getElementById('modal').classList.remove('show');};
document.getElementById('save').onclick=async()=>{
 try{
  if(rawMode){const el=document.getElementById('rawtext');if(el)await api('/api/raw',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:el.value})});}
  if(codeMode){const el=document.getElementById('edtext');if(el)await api('/api/raw',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:el.value})});}
  const r=await api('/api/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({file:data.file})});
  toast(t('saved')+' '+r.path);data=await api('/api/profile');render();}catch(e){toast(e.message);}
};
document.querySelectorAll('#langseg button').forEach(b=>b.onclick=()=>{lang=b.dataset.l;try{localStorage.setItem('hbk_lang',lang);}catch(e){}applyChrome();});
document.getElementById('q').oninput=()=>{if(!rawMode&&!codeMode)render();};
(async function(){
 try{const f=await api('/api/files');files=f.files;data=await api('/api/profile');codeMode=(data.file==='soul');applyChrome();}
 catch(e){document.getElementById('content').innerHTML='<div class="empty">'+esc(e.message)+'</div>';}
})();
</script>
</body>
</html>"""


def main() -> None:
    if not single_instance():
        return
    load_geometry()
    load_file(os.environ.get("MPE_FILE", "machine"), fresh=True)
    threading.Thread(target=serve, daemon=True).start()
    time.sleep(1.0)

    requested = os.environ.get("MPE_LANG", "").lower()
    has_env = requested in ("pt", "en")
    default_lang = requested if has_env else "pt"
    app_theme = os.environ.get("MPE_APP_THEME", "dark").lower()
    ed_theme = os.environ.get("MPE_ED_THEME", "dark").lower()
    html = (
        HTML.replace("__PORT__", str(PORT))
        .replace("__DEFAULT_LANG__", default_lang)
        .replace("__ENV_ACTIVE__", "1" if has_env else "0")
        .replace("__APP_THEME__", app_theme if app_theme in ("dark", "light") else "dark")
        .replace("__ED_THEME__", ed_theme if ed_theme in ("dark", "light") else "dark")
    )
    geometry = load_geometry()
    win = webview.create_window(
        f"{TITLE} - HermesBackBoneKit",
        html=html,
        width=geometry["w"], height=geometry["h"], x=geometry["x"], y=geometry["y"],
        min_size=(900, 600), text_select=True,
    )
    try:
        win.events.closed += lambda: save_geometry(win)
    except Exception:
        pass
    webview.start()
    save_geometry(win)
    _log("info", "app closed")


if __name__ == "__main__":
    main()
