from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_GRAPH_PATH = Path(__file__).with_name("graph-data.json")
ALLOWED_CLASSES = {
    "Phase",
    "Concept",
    "Artifact",
    "Component",
    "Retriever",
    "Document",
    "QuestionType",
    "KPI",
    "FailureCase",
}
ALLOWED_RELATIONS = {
    "PRODUCES",
    "USES",
    "EXTENDS_TO",
    "SUPPORTS",
    "FEEDS",
    "DEPENDS_ON",
    "IMPROVES",
    "ENABLES",
    "SELECTS",
    "EVALUATED_BY",
    "HAS_FAILURE_CASE",
    "CITES",
}


def load_graph(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def path_exists(source_path: str) -> bool:
    return (REPO_ROOT / source_path).exists()


def validate_nodes(nodes: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    seen_aliases: dict[str, str] = {}

    for index, node in enumerate(nodes):
        prefix = f"nodes[{index}]"
        for field in ["canonical_id", "name", "class", "source_path"]:
            if not node.get(field):
                errors.append(f"{prefix} is missing required field '{field}'.")

        canonical_id = node.get("canonical_id")
        if canonical_id in seen_ids:
            errors.append(f"{prefix} duplicates canonical_id '{canonical_id}'.")
        if canonical_id:
            seen_ids.add(canonical_id)

        node_class = node.get("class")
        if node_class and node_class not in ALLOWED_CLASSES:
            errors.append(f"{prefix} has unsupported class '{node_class}'.")

        source_path = node.get("source_path")
        if source_path and not path_exists(source_path):
            errors.append(f"{prefix} source_path does not exist: {source_path}")

        for alias in node.get("aliases", []):
            alias_key = alias.strip().lower()
            if not alias_key:
                errors.append(f"{prefix} has an empty alias.")
                continue
            owner = seen_aliases.get(alias_key)
            if owner and owner != canonical_id:
                errors.append(
                    f"{prefix} alias '{alias}' collides with node '{owner}'."
                )
            else:
                seen_aliases[alias_key] = canonical_id

    return errors


def validate_edges(edges: list[dict[str, Any]], node_ids: set[str]) -> list[str]:
    errors: list[str] = []

    for index, edge in enumerate(edges):
        prefix = f"edges[{index}]"
        for field in ["source", "relation", "target", "source_path", "source_id", "target_id"]:
            if not edge.get(field):
                errors.append(f"{prefix} is missing required field '{field}'.")

        relation = edge.get("relation")
        if relation and relation not in ALLOWED_RELATIONS:
            errors.append(f"{prefix} has unsupported relation '{relation}'.")

        for field in ["source_id", "target_id"]:
            node_id = edge.get(field)
            if node_id and node_id not in node_ids:
                errors.append(f"{prefix} references unknown {field}: {node_id}")

        source_path = edge.get("source_path")
        if source_path and not path_exists(source_path):
            errors.append(f"{prefix} source_path does not exist: {source_path}")

        confidence = edge.get("confidence")
        if not isinstance(confidence, (int, float)):
            errors.append(f"{prefix} confidence must be numeric.")
        elif not 0 <= float(confidence) <= 1:
            errors.append(f"{prefix} confidence must be between 0 and 1.")

    return errors


def validate_graph(path: Path = DEFAULT_GRAPH_PATH) -> dict[str, Any]:
    data = load_graph(path)
    errors: list[str] = []

    nodes = data.get("nodes")
    edges = data.get("edges")
    if not isinstance(nodes, list):
        errors.append("Top-level 'nodes' must be a list.")
        nodes = []
    if not isinstance(edges, list):
        errors.append("Top-level 'edges' must be a list.")
        edges = []

    errors.extend(validate_nodes(nodes))
    node_ids = {
        node["canonical_id"]
        for node in nodes
        if isinstance(node, dict) and node.get("canonical_id")
    }
    errors.extend(validate_edges(edges, node_ids))

    return {
        "graph_path": str(path),
        "schema_version": data.get("schema_version"),
        "node_count": len(nodes),
        "edge_count": len(edges),
        "valid": not errors,
        "errors": errors,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate graph-data.json canonical schema.")
    parser.add_argument("--graph", type=Path, default=DEFAULT_GRAPH_PATH)
    parser.add_argument("--pretty", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = validate_graph(args.graph)
    if args.pretty:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False))
    if not result["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
