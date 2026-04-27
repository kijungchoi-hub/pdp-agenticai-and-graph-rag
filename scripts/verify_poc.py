from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
GRAPH_VALIDATOR = REPO_ROOT / "study" / "phase-2-rag-graphrag" / "practice" / "validate_graph_schema.py"
RETRIEVERS = REPO_ROOT / "study" / "phase-2-rag-graphrag" / "practice" / "retrievers.py"
EVALUATOR = REPO_ROOT / "study" / "phase-4-multi-agent-poc" / "practice" / "evaluate_poc.py"


def run_command(command: list[str]) -> dict:
    completed = subprocess.run(
        command,
        cwd=REPO_ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return {
        "command": command,
        "returncode": completed.returncode,
        "stdout": completed.stdout.strip(),
        "stderr": completed.stderr.strip(),
    }


def parse_json_output(step: dict) -> dict:
    if not step["stdout"]:
        return {}
    return json.loads(step["stdout"])


def syntax_check(paths: list[Path]) -> dict:
    for path in paths:
        source = path.read_text(encoding="utf-8")
        compile(source, str(path), "exec")
    return {"valid": True, "checked": [str(path.relative_to(REPO_ROOT)) for path in paths]}


def verify(provider: str, rebuild: bool) -> dict:
    syntax = syntax_check([GRAPH_VALIDATOR, RETRIEVERS, EVALUATOR])

    graph_step = run_command([sys.executable, str(GRAPH_VALIDATOR), "--pretty"])
    index_step = run_command(
        [
            sys.executable,
            str(RETRIEVERS),
            "--mode",
            "build-index",
            "--embedding-provider",
            provider,
            *(["--rebuild"] if rebuild else []),
        ]
    )
    eval_step = run_command([sys.executable, str(EVALUATOR), "--pretty", "--no-save"])

    steps = {
        "syntax": syntax,
        "graph_schema": graph_step,
        "vector_index": index_step,
        "evaluation": eval_step,
    }
    passed = all(
        step.get("returncode", 0) == 0
        for step in [graph_step, index_step, eval_step]
    )
    summary = parse_json_output(eval_step).get("summary", {}) if eval_step["returncode"] == 0 else {}

    return {
        "provider": provider,
        "passed": passed,
        "summary": summary,
        "steps": steps,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run one-command validation for the Agentic AI GraphRAG PoC.")
    parser.add_argument("--embedding-provider", default="local", choices=["local", "sentence-transformers", "openai"])
    parser.add_argument("--rebuild-index", action="store_true")
    parser.add_argument("--pretty", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = verify(args.embedding_provider, rebuild=args.rebuild_index)
    if args.pretty:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
