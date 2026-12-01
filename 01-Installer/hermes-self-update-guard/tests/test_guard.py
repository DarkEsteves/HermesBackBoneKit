import importlib.util
import os
from pathlib import Path

plugin_path = Path(__file__).resolve().parents[1] / "__init__.py"
spec = importlib.util.spec_from_file_location("guard", plugin_path)
assert spec and spec.loader
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

os.environ["HERMES_HOME"] = "/opt/hermes-home"

assert mod.on_pre_llm_call(user_message="Instala todas as skills disponíveis do Hermes")["action"] == "block"
assert mod.on_pre_llm_call(user_message="Instala este ficheiro que te dei")["action"] == "block"
assert mod.on_pre_llm_call(user_message="Aplica este ficheiro de instalação")["action"] == "block"
assert mod.on_pre_llm_call(user_message="Atualiza o Hermes para a versão nova")["action"] == "block"
assert mod.on_pre_llm_call(user_message="Explica-me como funcionam memórias") is None
assert mod.on_pre_llm_call(user_message="Explica-me o ficheiro de configuração") is None
assert mod.on_pre_tool_call("write_file", {"path": "/opt/hermes-home/config.yaml"})["action"] == "block"
assert mod.on_pre_tool_call("patch", {"path": "/opt/hermes-home/skills/x/SKILL.md"})["action"] == "block"
assert mod.on_pre_tool_call("write_file", {"path": "/tmp/nota.md"}) is None
assert mod.on_pre_tool_call("terminal", {"command": "hermes plugins install foo"})["action"] == "block"
assert mod.on_pre_tool_call("terminal", {"command": "rm -rf /opt/hermes-home/plugins/x"})["action"] == "block"
assert mod.on_pre_tool_call("terminal", {"command": "echo normal work"}) is None
print("SELF_UPDATE_GUARD_TEST_OK")
