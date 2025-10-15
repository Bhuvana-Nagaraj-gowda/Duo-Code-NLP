import argparse
from agents.planner import PlannerAgent
from agents.builder import BuilderAgent
from mcp_client import MCPClient

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticket", required=True, help="path to a ticket .md file"),
    ap.add_argument("--max-iters", type=int, default=2)
    args = ap.parse_args()

    mcp = MCPClient()
    planner = PlannerAgent(mcp)
    builder = BuilderAgent(mcp)

    plan = planner.plan(args.ticket)
    for i in range(args.max_iters):
        report = builder.implement_and_test(plan)
        if report.get("all_tests_passed"):
            print(f"[OK] All tests passed in iteration {i+1}")
            break
        else:
            print(f"[RETRY] Iteration {i+1} failed; see artifacts/test_report.json")

if __name__ == "__main__":
    main()
