# DuoCoder-NLP (Two-Agent MCP Project)

**DuoCoder-NLP** is a master-level **NLP + multi-agent** project scaffold. It implements two cooperating agents:

- **Spec-Planner (Agent A):** consumes a natural-language ticket and produces a concrete plan, acceptance criteria, and pytest stubs.
- **Builder-Verifier (Agent B):** implements code to satisfy the plan, runs tests, and iterates until success.

The system is designed to use **Model Context Protocol (MCP)** tools for `fs`, `git`, `process`, `http`, and `metrics`. If MCP is not available, a local fallback is used so you can run everything out-of-the-box.

---

## Quickstart

```bash
# 1) Create a fresh environment
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) (Optional) If you have MCP tools, export any variables required by your MCP servers here.

# 4) Run a sample ticket end-to-end
python scripts/run_experiment.py --ticket tickets/001_add_sarcasm_detection.md --max-iters 2
```

This will:
1. Planner writes `artifacts/design.md`, `tests/test_generated_*.py`, and a data plan.
2. Builder implements/updates `nlp/` code, runs unit tests via the `process` tool (or local fallback), and produces `artifacts/test_report.json`.
3. You’ll see metrics and logs in `artifacts/`.

---

## Project Structure

```
duocoder-nlp/
  agents/
    planner.py          # Spec → plan, tests, data plan
    builder.py          # Implement plan, run tests, retrain/reeval
  nlp/
    models.py           # Simple baseline models
    data.py             # Load datasets (TweetEval, etc.)
    train.py            # Train/eval loop
    eval_utils.py
  tickets/
    001_add_sarcasm_detection.md
  tests/
    test_sanity.py      # Always-on smoke test
  scripts/
    run_experiment.py   # Orchestrates two-agent loop
  mcp_client.py         # MCP adapter with local fallback
  requirements.txt
  README.md
```

---

## MCP Integration

This repo runs **with or without** MCP:
- **With MCP:** Configure MCP servers (e.g., fs/git/process/http/metrics) and set any required env vars. The `mcp_client.py` adapter will route tool invocations to MCP.
- **Without MCP:** We fall back to a local shim using Python (`pathlib`, `subprocess`, `gitpython` optional).

You can later swap `LocalTooling` with true MCP calls by replacing shim methods in `MCPClient` with your SDK’s `tools/list` and `tools/call` API calls.

---

## Experiment Idea

The default ticket **adds sarcasm detection** to a sentiment baseline using the TweetEval dataset. Planner generates acceptance tests; Builder implements the classification head and triggers training. You can add more tickets under `tickets/` for ablations (summarization, RAG-QA, multilingual sentiment).

---

## Paper/Report Hooks

- Log run metadata in `artifacts/run_meta.json` and `artifacts/test_report.json`.
- Compare single-agent (`--single-agent`) vs dual-agent performance.
- Record tool-call counts, wall-clock, and token usage (if you add an LLM).

---

## License

MIT
