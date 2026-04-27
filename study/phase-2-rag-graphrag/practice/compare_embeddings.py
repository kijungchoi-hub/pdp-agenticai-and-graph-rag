from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
PHASE4_PRACTICE = REPO_ROOT / "study" / "phase-4-multi-agent-poc" / "practice"
if str(PHASE4_PRACTICE) not in sys.path:
    sys.path.insert(0, str(PHASE4_PRACTICE))

import evaluate_poc
import retrievers


DEFAULT_OUTPUT = REPO_ROOT / "study" / "phase-4-multi-agent-poc" / "reports" / "embedding-comparison.json"


def evaluate_provider(provider: str, rebuild: bool) -> dict[str, Any]:
    os.environ["EMBEDDING_PROVIDER"] = provider
    retrievers.build_sqlite_vector_store(rebuild=rebuild, provider_name=provider)
    result = evaluate_poc.run_evaluation(evaluate_poc.DEFAULT_DATASET)
    result["provider"] = provider
    result["embedding_model"] = retrievers.get_embedding_provider(provider).name
    return {
        "provider": provider,
        "embedding_model": result["embedding_model"],
        "summary": result["summary"],
        "cases": result["cases"],
    }


def run_comparison(providers: list[str], rebuild: bool) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    failures: list[dict[str, str]] = []
    for provider in providers:
        try:
            results.append(evaluate_provider(provider, rebuild=rebuild))
        except Exception as exc:
            failures.append({"provider": provider, "error": str(exc)})

    return {
        "providers": providers,
        "results": results,
        "failures": failures,
    }


def format_percent(value: float) -> str:
    return f"{value * 100:.1f}%"


def write_markdown(result: dict[str, Any], json_output: Path) -> Path:
    markdown_path = json_output.with_suffix(".md")
    lines = [
        "# Embedding Provider Comparison",
        "",
        "| Provider | Model | Router | Retrieval | Success Match | Citation | E2E | Avg Latency |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for item in result["results"]:
        summary = item["summary"]
        lines.append(
            "| {provider} | `{model}` | {router} | {retrieval} | {success} | {citation} | {e2e} | {latency}ms |".format(
                provider=item["provider"],
                model=item["embedding_model"],
                router=format_percent(summary["router_accuracy"]),
                retrieval=format_percent(summary["retrieval_accuracy"]),
                success=format_percent(summary["success_match_rate"]),
                citation=format_percent(summary["citation_coverage"]),
                e2e=format_percent(summary["end_to_end_success_rate"]),
                latency=summary["average_latency_ms"],
            )
        )

    if result["failures"]:
        lines.extend(["", "## Failures", ""])
        for failure in result["failures"]:
            lines.append(f"- `{failure['provider']}`: {failure['error']}")

    markdown_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return markdown_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compare embedding providers on the Phase 4 PoC eval set.")
    parser.add_argument(
        "--providers",
        nargs="+",
        default=["local", "sentence-transformers"],
        help="Providers to compare: local, sentence-transformers, openai.",
    )
    parser.add_argument("--rebuild", action="store_true", help="Rebuild the SQLite vector index for each provider.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--pretty", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = run_comparison(args.providers, rebuild=args.rebuild)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    markdown_path = write_markdown(result, args.output)
    result["saved_reports"] = [str(args.output), str(markdown_path)]
    if args.pretty:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False))
    if result["failures"] and not result["results"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
