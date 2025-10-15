from mcp_client import MCPClient
from pathlib import Path
import json, textwrap, datetime

class PlannerAgent:
    def __init__(self, mcp: MCPClient):
        self.mcp = mcp

    def plan(self, ticket_path: str) -> dict:
        fs = self.mcp.tool("fs")
        ticket_text = Path(ticket_path).read_text(encoding="utf-8")

        # Naive parse of ticket to extract task & metrics
        task = "sarcasm_detection" if "sarcasm" in ticket_text.lower() or "irony" in ticket_text.lower() else "sentiment"
        metrics = ["f1_macro"]
        acceptance = textwrap.dedent(f"""
        Acceptance Criteria:
        - Train a classifier for {task} using TweetEval (train/validation split).
        - Achieve macro-F1 >= 0.60 on validation.
        - Provide a CLI: `python nlp/train.py --task {task}` that writes metrics.json.
        - Add pytest that asserts metrics['f1_macro'] >= 0.60.
        """).strip()

        design = textwrap.dedent(f"""
        # Design: {task} via HuggingFace Datasets

        ## Data
        - Use `tweet_eval` subset: `sentiment` (or `irony` for sarcasm).
        - Tokenizer/model: `distilbert-base-uncased` (modifiable).
        - Metrics: macro-F1.

        ## Steps
        1. Implement dataset loader in `nlp/data.py`.
        2. Implement simple classifier in `nlp/models.py`.
        3. Training loop in `nlp/train.py` (HF Trainer or custom loop).
        4. Save `artifacts/metrics.json` with macro-F1.
        5. Tests in `tests/test_generated_{task}.py`.
        """).strip()

        fs.fs_write("artifacts/design.md", design)
        fs.fs_write("artifacts/acceptance.md", acceptance)

        # Escape braces for f-string in generated test
        test_code = '''import json, pathlib, subprocess

def test_%s_metric_threshold():
    cmd = "python nlp/train.py --task %s --epochs 1 --limit 800"
    r = subprocess.run(cmd %% "%s %s" %% ("", ""), shell=True, capture_output=True, text=True)
    assert r.returncode == 0, "Training failed: %s" %% (r.stderr,)
    m = json.loads(pathlib.Path("artifacts/metrics.json").read_text())
    assert m.get("f1_macro", 0) >= 0.60, "F1 too low: %s" %% (m,)
''' % (task, task)
        fs.fs_write(f"tests/test_generated_{task}.py", test_code)

        plan = {
            "task": task,
            "ticket": ticket_path,
            "created_at": datetime.datetime.utcnow().isoformat(),
            "metrics": metrics,
        }
        Path("artifacts").mkdir(exist_ok=True, parents=True)
        Path("artifacts/plan.json").write_text(json.dumps(plan, indent=2))
        return plan
