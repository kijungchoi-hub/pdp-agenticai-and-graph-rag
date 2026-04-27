from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from statistics import mean
from typing import Any

from poc_cli import run_workflow


DEFAULT_DATASET = Path(__file__).with_name("eval-queries.jsonl")
DEFAULT_REPORT_DIR = Path(__file__).resolve().parents[1] / "reports"


def load_dataset(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def citation_sources(result: dict[str, Any]) -> set[str]:
    return {
        citation["source_path"]
        for citation in result["answer"]["citations"]
    }


def score_case(expected: dict[str, Any], result: dict[str, Any]) -> dict[str, Any]:
    sources = citation_sources(result)
    expected_sources = set(expected.get("expected_sources", []))
    source_hit = not expected_sources or bool(sources & expected_sources)
    router_hit = result["router"]["selected_retriever"] == expected["expected_router"]
    success_hit = result["metrics"]["success"] == expected["expected_success"]

    return {
        "id": expected["id"],
        "query": expected["query"],
        "expected_router": expected["expected_router"],
        "actual_router": result["router"]["selected_retriever"],
        "router_hit": router_hit,
        "source_hit": source_hit,
        "expected_success": expected["expected_success"],
        "actual_success": result["metrics"]["success"],
        "success_hit": success_hit,
        "latency_ms": result["metrics"]["latency_ms"],
        "citation_count": result["metrics"]["citation_count"],
        "failure": result["metrics"]["failure"],
    }


def summarize(scores: list[dict[str, Any]]) -> dict[str, Any]:
    total = len(scores)
    successful_scores = [score for score in scores if score["actual_success"]]
    return {
        "total": total,
        "router_accuracy": round(sum(score["router_hit"] for score in scores) / total, 4),
        "retrieval_accuracy": round(sum(score["source_hit"] for score in scores) / total, 4),
        "success_match_rate": round(sum(score["success_hit"] for score in scores) / total, 4),
        "citation_coverage": round(
            sum(score["citation_count"] > 0 for score in successful_scores) / max(len(successful_scores), 1),
            4,
        ),
        "end_to_end_success_rate": round(
            sum(
                score["router_hit"] and score["source_hit"] and score["success_hit"]
                for score in scores
            )
            / total,
            4,
        ),
        "average_latency_ms": round(mean(score["latency_ms"] for score in scores), 2),
    }


def run_evaluation(dataset_path: Path) -> dict[str, Any]:
    cases = load_dataset(dataset_path)
    scores = [
        score_case(case, run_workflow(case["query"]))
        for case in cases
    ]
    return {
        "dataset": str(dataset_path),
        "summary": summarize(scores),
        "cases": scores,
    }


def write_json_report(result: dict[str, Any], output_dir: Path) -> Path:
    path = output_dir / "evaluation-report.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def write_csv_report(result: dict[str, Any], output_dir: Path) -> Path:
    path = output_dir / "evaluation-cases.csv"
    cases = result["cases"]
    fieldnames = list(cases[0].keys()) if cases else []
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cases)
    return path


def format_percent(value: float) -> str:
    return f"{value * 100:.1f}%"


def write_markdown_report(result: dict[str, Any], output_dir: Path) -> Path:
    summary = result["summary"]
    lines = [
        "# Phase 4 PoC Evaluation Report",
        "",
        f"- Dataset: `{result['dataset']}`",
        f"- Total cases: {summary['total']}",
        f"- Router accuracy: {format_percent(summary['router_accuracy'])}",
        f"- Retrieval accuracy: {format_percent(summary['retrieval_accuracy'])}",
        f"- Success match rate: {format_percent(summary['success_match_rate'])}",
        f"- Citation coverage: {format_percent(summary['citation_coverage'])}",
        f"- End-to-end success rate: {format_percent(summary['end_to_end_success_rate'])}",
        f"- Average latency: {summary['average_latency_ms']}ms",
        "",
        "## Cases",
        "",
        "| ID | Router | Source Hit | Success | Latency | Citations | Failure |",
        "| --- | --- | --- | --- | ---: | ---: | --- |",
    ]
    for case in result["cases"]:
        lines.append(
            "| {id} | {actual_router} | {source_hit} | {actual_success} | {latency_ms} | {citation_count} | {failure} |".format(
                **case
            )
        )
    path = output_dir / "evaluation-report.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def save_reports(result: dict[str, Any], output_dir: Path) -> list[str]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = [
        write_json_report(result, output_dir),
        write_csv_report(result, output_dir),
        write_markdown_report(result, output_dir),
    ]
    return [str(path) for path in paths]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate the Phase 4 PoC workflow.")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_REPORT_DIR)
    parser.add_argument("--no-save", action="store_true", help="Print only; do not write report files.")
    parser.add_argument("--pretty", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = run_evaluation(args.dataset)
    if not args.no_save:
        result["saved_reports"] = save_reports(result, args.output_dir)
    if args.pretty:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
