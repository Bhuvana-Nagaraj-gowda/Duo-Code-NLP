import json, subprocess, pathlib, time
from typing import Any, Dict

class LocalTooling:
    """Local fallback for MCP tools. Replace with real MCP integration later."""
    def fs_read(self, path: str) -> str:
        return pathlib.Path(path).read_text(encoding="utf-8")

    def fs_write(self, path: str, content: str) -> None:
        p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def process_run(self, cmd: str, cwd: str = ".") -> Dict[str, Any]:
        start = time.time()
        proc = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        return {
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "elapsed_sec": time.time() - start,
        }

    def metrics_log(self, payload: Dict[str, Any], path: str = "artifacts/metrics.log"):
        p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload) + "\n")

class MCPClient:
    def __init__(self):
        # If you have real MCP, initialize SDK clients here.
        self.local = LocalTooling()

    def tool(self, name: str):
        # Simple dispatcher. Swap in real MCP tool calls.
        if name in ["fs", "filesystem"]:
            return self.local
        if name in ["process", "exec"]:
            return self.local
        if name in ["metrics"]:
            return self.local
        # Extend: "git", "http", "search", etc.
        return self.local
