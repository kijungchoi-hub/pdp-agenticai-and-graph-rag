from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
GRAPH_DATA_PATH = Path(__file__).with_name("graph-data.json")
EMBEDDING_DIMS = 256
DOC_GLOBS = [
    "plan/*.md",
    "data/*.md",
    "study/phase-1-agentic-ai/*.md",
    "study/phase-2-rag-graphrag/*.md",
    "study/phase-3-ontology-kg/*.md",
    "study/phase-4-multi-agent-poc/*.md",
]


@dataclass(frozen=True)
class Chunk:
    content: str
    source_path: str
    heading: str
    phase: str
    doc_type: str
    chunk_index: int


@dataclass(frozen=True)
class GraphEdge:
    source: str
    relation: str
    target: str
    source_path: str


def tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9가-힣]+", text.lower())


def graph_tokens(text: str) -> set[str]:
    generic = {
        "phase",
        "retriever",
        "어떤",
        "무엇",
        "어떻게",
        "연결",
        "되는가",
        "의존하는가",
    }
    return set(tokenize(text)) - generic


def infer_phase(path: Path) -> str:
    for part in path.parts:
        if part.startswith("phase-"):
            return part
    return "project"


def infer_doc_type(path: Path) -> str:
    if "plan" in path.parts:
        return "plan"
    if "data" in path.parts:
        return "source"
    return "study"


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for pattern in DOC_GLOBS:
        files.extend(REPO_ROOT.glob(pattern))
    return sorted(path for path in files if path.is_file())


def split_markdown(path: Path) -> list[Chunk]:
    text = path.read_text(encoding="utf-8")
    chunks: list[Chunk] = []
    heading = path.stem
    lines: list[str] = []

    def flush() -> None:
        if not lines:
            return
        content = "\n".join(lines).strip()
        if content:
            chunks.append(
                Chunk(
                    content=content,
                    source_path=str(path.relative_to(REPO_ROOT)).replace("\\", "/"),
                    heading=heading,
                    phase=infer_phase(path),
                    doc_type=infer_doc_type(path),
                    chunk_index=len(chunks),
                )
            )
        lines.clear()

    for line in text.splitlines():
        if line.startswith("#"):
            flush()
            heading = line.lstrip("#").strip() or path.stem
        else:
            lines.append(line)
    flush()
    return chunks


def load_chunks() -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in iter_markdown_files():
        chunks.extend(split_markdown(path))
    return chunks


def embed_text(text: str, dims: int = EMBEDDING_DIMS) -> list[float]:
    vector = [0.0] * dims
    for token in tokenize(text):
        digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
        index = int.from_bytes(digest[:4], "big") % dims
        sign = 1.0 if digest[4] % 2 == 0 else -1.0
        vector[index] += sign

    norm = math.sqrt(sum(value * value for value in vector))
    if norm == 0:
        return vector
    return [value / norm for value in vector]


def cosine_similarity(left: list[float], right: list[float]) -> float:
    return sum(left_value * right_value for left_value, right_value in zip(left, right))


def build_vector_index() -> list[tuple[Chunk, list[float]]]:
    return [
        (chunk, embed_text(f"{chunk.heading}\n{chunk.content}"))
        for chunk in load_chunks()
    ]


def vector_retriever(query: str, top_k: int = 5) -> list[dict]:
    query_vector = embed_text(query)
    results: list[tuple[float, Chunk]] = []

    for chunk, chunk_vector in build_vector_index():
        score = cosine_similarity(query_vector, chunk_vector)
        if score > 0:
            results.append((score, chunk))

    ranked = sorted(results, key=lambda item: item[0], reverse=True)[:top_k]
    return [
        {
            "content": chunk.content[:500],
            "score": round(score, 4),
            "source_path": chunk.source_path,
            "heading": chunk.heading,
            "phase": chunk.phase,
            "doc_type": chunk.doc_type,
        }
        for score, chunk in ranked
    ]


def build_graph() -> list[GraphEdge]:
    data = json.loads(GRAPH_DATA_PATH.read_text(encoding="utf-8"))
    return [GraphEdge(**edge) for edge in data["edges"]]


def graph_retriever(query: str, max_hops: int = 2) -> list[dict]:
    query_tokens = graph_tokens(query)
    graph = build_graph()
    adjacency: dict[str, list[GraphEdge]] = defaultdict(list)
    for edge in graph:
        adjacency[edge.source].append(edge)
        adjacency[edge.target].append(
            GraphEdge(edge.target, f"INVERSE_{edge.relation}", edge.source, edge.source_path)
        )

    seeds = {
        node
        for edge in graph
        for node in (edge.source, edge.target)
        if query_tokens & graph_tokens(node)
    }
    if not seeds:
        seeds = {"Retrieval Router", "Hybrid Retriever"}

    paths: list[dict] = []
    queue: list[tuple[str, list[GraphEdge]]] = [(seed, []) for seed in seeds]
    while queue and len(paths) < 8:
        node, path = queue.pop(0)
        if len(path) >= max_hops:
            continue
        for edge in adjacency[node]:
            new_path = path + [edge]
            paths.append(
                {
                    "path": [
                        item
                        for graph_edge in new_path
                        for item in (graph_edge.source, graph_edge.relation, graph_edge.target)
                    ],
                    "reason": f"Matched graph concept near '{node}'.",
                    "source_path": edge.source_path,
                }
            )
            queue.append((edge.target, new_path))
    return paths


def hybrid_retriever(query: str, top_k: int = 3) -> dict:
    return {
        "vector": vector_retriever(query, top_k=top_k),
        "graph": graph_retriever(query, max_hops=2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 2 retrieval prototypes.")
    parser.add_argument("query", nargs="*", default=["Tool Calling과 Retriever는 어떻게 연결되는가?"])
    parser.add_argument("--mode", choices=["vector", "graph", "hybrid"], default="hybrid")
    args = parser.parse_args()
    query = " ".join(args.query)

    if args.mode == "vector":
        result = vector_retriever(query)
    elif args.mode == "graph":
        result = graph_retriever(query)
    else:
        result = hybrid_retriever(query)

    print(result)


if __name__ == "__main__":
    main()
