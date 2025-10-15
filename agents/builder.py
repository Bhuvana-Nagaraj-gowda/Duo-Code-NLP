from mcp_client import MCPClient
from pathlib import Path
import json

class BuilderAgent:
    def __init__(self, mcp: MCPClient):
        self.mcp = mcp

    def implement_and_test(self, plan: dict) -> dict:
        process = self.mcp.tool("process")
        result = process.process_run("pytest -q")
        report = {
            "returncode": result["returncode"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
            "elapsed_sec": result["elapsed_sec"],
            "all_tests_passed": result["returncode"] == 0
        }
        Path("artifacts").mkdir(exist_ok=True, parents=True)
        Path("artifacts/test_report.json").write_text(json.dumps(report, indent=2))
        return report
