from __future__ import annotations

import argparse
import hashlib
import os
import json
import math
import re
import sqlite3
import urllib.error
import urllib.request
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
GRAPH_DATA_PATH = Path(__file__).with_name("graph-data.json")
VECTOR_DB_PATH = Path(__file__).with_name("vector-index.sqlite")
EMBEDDING_DIMS = 256
DEFAULT_OPENAI_EMBEDDING_MODEL = "text-embedding-3-small"
DEFAULT_SENTENCE_TRANSFORMER_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DOC_GLOBS = [
    "plan/*.md",
    "data/*.md",
    "study/phase-1-agentic-ai/*.md",
    "study/phase-2-rag-graphrag/*.md",
    "study/phase-3-ontology-kg/*.md",
    "study/phase-4-multi-agent-poc/*.md",
]


def load_env_file(path: Path | None = None) -> None:
    env_path = path or REPO_ROOT / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


load_env_file()


@dataclass(frozen=True)
class Chunk:
    content: str
    source_path: str
    heading: str
    phase: str
    doc_type: str
    chunk_index: int


@dataclass(frozen=True)
class GraphNode:
    canonical_id: str
    name: str
    node_class: str
    aliases: tuple[str, ...]
    source_path: str
    phase: str | None
    status: str | None


@dataclass(frozen=True)
class GraphEdge:
    source: str
    relation: str
    target: str
    source_path: str
    source_id: str | None = None
    target_id: str | None = None
    confidence: float = 1.0


class EmbeddingProvider:
    name = "base"

    def embed(self, text: str) -> list[float]:
        raise NotImplementedError


class LocalHashEmbeddingProvider(EmbeddingProvider):
    name = "local-hash-embedding-v1"

    def __init__(self, dims: int = EMBEDDING_DIMS) -> None:
        self.dims = dims

    def embed(self, text: str) -> list[float]:
        vector = [0.0] * self.dims
        for token in tokenize(text):
            digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
            index = int.from_bytes(digest[:4], "big") % self.dims
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[index] += sign
        return normalize_vector(vector)


class SentenceTransformerEmbeddingProvider(EmbeddingProvider):
    def __init__(self, model_name: str | None = None) -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:
            raise RuntimeError(
                "sentence-transformers is not installed. Install it or use EMBEDDING_PROVIDER=local."
            ) from exc

        self.model_name = model_name or os.getenv(
            "SENTENCE_TRANSFORMER_MODEL",
            DEFAULT_SENTENCE_TRANSFORMER_MODEL,
        )
        self.name = f"sentence-transformers:{self.model_name}"
        self.model = SentenceTransformer(self.model_name)

    def embed(self, text: str) -> list[float]:
        vector = self.model.encode(text, normalize_embeddings=True)
        return [float(value) for value in vector]


class OpenAIEmbeddingProvider(EmbeddingProvider):
    def __init__(self, model: str | None = None) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required when EMBEDDING_PROVIDER=openai.")
        self.api_key = api_key
        self.model = model or os.getenv("OPENAI_EMBEDDING_MODEL", DEFAULT_OPENAI_EMBEDDING_MODEL)
        self.name = f"openai:{self.model}"

    def embed(self, text: str) -> list[float]:
        payload = json.dumps({"model": self.model, "input": text}).encode("utf-8")
        request = urllib.request.Request(
            "https://api.openai.com/v1/embeddings",
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(f"OpenAI embeddings request failed: {exc}") from exc
        return normalize_vector([float(value) for value in data["data"][0]["embedding"]])


def tokenize(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9가-힣]+", text.lower())


def normalize_vector(vector: list[float]) -> list[float]:
    norm = math.sqrt(sum(value * value for value in vector))
    if norm == 0:
        return vector
    return [value / norm for value in vector]


def get_embedding_provider(provider_name: str | None = None) -> EmbeddingProvider:
    selected = (provider_name or os.getenv("EMBEDDING_PROVIDER", "local")).lower()
    if selected in {"local", "hash", "local-hash"}:
        return LocalHashEmbeddingProvider()
    if selected in {"sentence-transformers", "sentence_transformers", "st"}:
        return SentenceTransformerEmbeddingProvider()
    if selected == "openai":
        return OpenAIEmbeddingProvider()
    raise ValueError(f"Unsupported embedding provider: {selected}")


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


def canonical_slug(text: str) -> str:
    return "-".join(tokenize(text))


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
    parent_heading = path.stem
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
                    heading=heading if heading == parent_heading else f"{parent_heading} > {heading}",
                    phase=infer_phase(path),
                    doc_type=infer_doc_type(path),
                    chunk_index=len(chunks),
                )
            )
        lines.clear()

    for line in text.splitlines():
        if line.startswith("#"):
            flush()
            level = len(line) - len(line.lstrip("#"))
            clean_heading = line.lstrip("#").strip() or path.stem
            if level <= 2:
                parent_heading = clean_heading
            heading = clean_heading
        else:
            lines.append(line)
    flush()
    return chunks


def load_chunks() -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in iter_markdown_files():
        chunks.extend(split_markdown(path))
    return chunks


def embed_text(text: str, provider: EmbeddingProvider | None = None) -> list[float]:
    return (provider or get_embedding_provider()).embed(text)


def serialize_vector(vector: list[float]) -> str:
    return json.dumps(vector, separators=(",", ":"))


def deserialize_vector(raw: str) -> list[float]:
    return [float(value) for value in json.loads(raw)]


def cosine_similarity(left: list[float], right: list[float]) -> float:
    return sum(left_value * right_value for left_value, right_value in zip(left, right))


def lexical_score(query: str, chunk: Chunk) -> float:
    query_tokens = set(tokenize(query))
    if not query_tokens:
        return 0.0
    text = f"{chunk.heading} {chunk.content} {chunk.source_path}"
    text_tokens = set(tokenize(text))
    overlap = len(query_tokens & text_tokens) / len(query_tokens)
    phrase_bonus = 0.0
    lowered_query = query.lower()
    lowered_text = text.lower()
    for phrase in ["agent", "llm", "vector", "graphrag", "retriever", "poc"]:
        if phrase in lowered_query and phrase in lowered_text:
            phrase_bonus += 0.03
    return min(overlap + phrase_bonus, 1.0)


def rerank_score(query: str, chunk: Chunk, embedding_score: float) -> float:
    source_bonus = 0.04 if chunk.doc_type in {"study", "plan"} else 0.0
    return (embedding_score * 0.78) + (lexical_score(query, chunk) * 0.18) + source_bonus


def build_vector_index(provider: EmbeddingProvider | None = None) -> list[tuple[Chunk, list[float]]]:
    embedding_provider = provider or get_embedding_provider()
    return [
        (chunk, embed_text(f"{chunk.heading}\n{chunk.content}", embedding_provider))
        for chunk in load_chunks()
    ]


def connect_vector_db(path: Path = VECTOR_DB_PATH) -> sqlite3.Connection:
    return sqlite3.connect(path)


def init_vector_db(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS chunks (
            id TEXT PRIMARY KEY,
            content TEXT NOT NULL,
            source_path TEXT NOT NULL,
            heading TEXT NOT NULL,
            phase TEXT NOT NULL,
            doc_type TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            embedding TEXT NOT NULL,
            embedding_model TEXT NOT NULL
        )
        """
    )
    connection.execute(
        "CREATE INDEX IF NOT EXISTS idx_chunks_source_path ON chunks(source_path)"
    )
    connection.commit()


def build_sqlite_vector_store(
    path: Path = VECTOR_DB_PATH,
    rebuild: bool = False,
    provider_name: str | None = None,
) -> Path:
    embedding_provider = get_embedding_provider(provider_name)
    with connect_vector_db(path) as connection:
        init_vector_db(connection)
        existing_models = {
            row[0]
            for row in connection.execute(
                "SELECT DISTINCT embedding_model FROM chunks"
            ).fetchall()
        }
        if existing_models and existing_models != {embedding_provider.name}:
            rebuild = True
        if rebuild:
            connection.execute("DELETE FROM chunks")

        existing_count = connection.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        if existing_count and not rebuild:
            return path

        for chunk, vector in build_vector_index(embedding_provider):
            chunk_id = f"{chunk.source_path}#{chunk.chunk_index}"
            connection.execute(
                """
                INSERT OR REPLACE INTO chunks (
                    id, content, source_path, heading, phase, doc_type,
                    chunk_index, embedding, embedding_model
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    chunk_id,
                    chunk.content,
                    chunk.source_path,
                    chunk.heading,
                    chunk.phase,
                    chunk.doc_type,
                    chunk.chunk_index,
                    serialize_vector(vector),
                    embedding_provider.name,
                ),
            )
        connection.commit()
    return path


def load_vector_rows(
    path: Path = VECTOR_DB_PATH,
    provider_name: str | None = None,
) -> list[tuple[Chunk, list[float]]]:
    build_sqlite_vector_store(path, provider_name=provider_name)
    with connect_vector_db(path) as connection:
        rows = connection.execute(
            """
            SELECT content, source_path, heading, phase, doc_type, chunk_index, embedding
            FROM chunks
            """
        ).fetchall()

    return [
        (
            Chunk(
                content=row[0],
                source_path=row[1],
                heading=row[2],
                phase=row[3],
                doc_type=row[4],
                chunk_index=int(row[5]),
            ),
            deserialize_vector(row[6]),
        )
        for row in rows
    ]


def vector_retriever(
    query: str,
    top_k: int = 5,
    use_sqlite: bool = True,
    provider_name: str | None = None,
) -> list[dict]:
    embedding_provider = get_embedding_provider(provider_name)
    query_vector = embed_text(query, embedding_provider)
    results: list[tuple[float, float, float, Chunk]] = []

    index = (
        load_vector_rows(provider_name=provider_name)
        if use_sqlite
        else build_vector_index(embedding_provider)
    )
    for chunk, chunk_vector in index:
        embedding_score = cosine_similarity(query_vector, chunk_vector)
        if embedding_score > 0:
            lexical = lexical_score(query, chunk)
            final_score = rerank_score(query, chunk, embedding_score)
            results.append((final_score, embedding_score, lexical, chunk))

    ranked = sorted(results, key=lambda item: item[0], reverse=True)[:top_k]
    return [
        {
            "content": chunk.content[:500],
            "score": round(final_score, 4),
            "embedding_score": round(embedding_score, 4),
            "lexical_score": round(lexical, 4),
            "source_path": chunk.source_path,
            "heading": chunk.heading,
            "phase": chunk.phase,
            "doc_type": chunk.doc_type,
            "vector_store": "sqlite" if use_sqlite else "memory",
            "embedding_model": embedding_provider.name,
        }
        for final_score, embedding_score, lexical, chunk in ranked
    ]


def parse_graph_node(raw: dict[str, Any]) -> GraphNode:
    return GraphNode(
        canonical_id=raw["canonical_id"],
        name=raw["name"],
        node_class=raw["class"],
        aliases=tuple(raw.get("aliases", [])),
        source_path=raw["source_path"],
        phase=raw.get("phase"),
        status=raw.get("status"),
    )


def parse_graph_edge(raw: dict[str, Any]) -> GraphEdge:
    return GraphEdge(
        source=raw["source"],
        relation=raw["relation"],
        target=raw["target"],
        source_path=raw["source_path"],
        source_id=raw.get("source_id"),
        target_id=raw.get("target_id"),
        confidence=float(raw.get("confidence", 1.0)),
    )


def load_graph_data() -> tuple[dict[str, GraphNode], list[GraphEdge]]:
    data = json.loads(GRAPH_DATA_PATH.read_text(encoding="utf-8"))
    nodes = {
        node.canonical_id: node
        for node in (parse_graph_node(item) for item in data.get("nodes", []))
    }
    edges = [parse_graph_edge(edge) for edge in data["edges"]]
    return nodes, edges


def build_graph() -> list[GraphEdge]:
    return load_graph_data()[1]


def node_search_text(node_id: str, nodes: dict[str, GraphNode], fallback_name: str) -> str:
    node = nodes.get(node_id)
    if node is None:
        return fallback_name
    return " ".join([node.name, node.node_class, *node.aliases])


def graph_retriever(query: str, max_hops: int = 2) -> list[dict]:
    query_tokens = graph_tokens(query)
    nodes, graph = load_graph_data()
    adjacency: dict[str, list[GraphEdge]] = defaultdict(list)
    for edge in graph:
        source_key = edge.source_id or edge.source
        target_key = edge.target_id or edge.target
        adjacency[source_key].append(edge)
        adjacency[target_key].append(
            GraphEdge(
                source=edge.target,
                relation=f"INVERSE_{edge.relation}",
                target=edge.source,
                source_path=edge.source_path,
                source_id=target_key,
                target_id=source_key,
                confidence=edge.confidence,
            )
        )

    seeds = {
        node_id
        for edge in graph
        for node_id, name in (
            (edge.source_id or edge.source, edge.source),
            (edge.target_id or edge.target, edge.target),
        )
        if query_tokens & graph_tokens(node_search_text(node_id, nodes, name))
    }
    if not seeds:
        seeds = {"component-retrieval-router", "retriever-hybrid"}

    paths: list[dict] = []
    queue: list[tuple[str, list[GraphEdge]]] = [(seed, []) for seed in seeds]
    while queue and len(paths) < 8:
        node_id, path = queue.pop(0)
        if len(path) >= max_hops:
            continue
        for edge in adjacency[node_id]:
            next_id = edge.target_id or edge.target
            new_path = path + [edge]
            paths.append(
                {
                    "path": [
                        item
                        for graph_edge in new_path
                        for item in (graph_edge.source, graph_edge.relation, graph_edge.target)
                    ],
                    "path_ids": [
                        item
                        for graph_edge in new_path
                        for item in (
                            graph_edge.source_id or canonical_slug(graph_edge.source),
                            graph_edge.relation,
                            graph_edge.target_id or canonical_slug(graph_edge.target),
                        )
                    ],
                    "confidence": round(min(graph_edge.confidence for graph_edge in new_path), 3),
                    "reason": f"Matched graph concept near '{nodes.get(node_id).name if node_id in nodes else node_id}'.",
                    "source_path": edge.source_path,
                }
            )
            queue.append((next_id, new_path))
    return paths


def hybrid_retriever(query: str, top_k: int = 3, provider_name: str | None = None) -> dict:
    return {
        "vector": vector_retriever(query, top_k=top_k, provider_name=provider_name),
        "graph": graph_retriever(query, max_hops=2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 2 retrieval prototypes.")
    parser.add_argument("query", nargs="*", default=["Tool Calling과 Retriever는 어떻게 연결되는가?"])
    parser.add_argument("--mode", choices=["vector", "graph", "hybrid", "build-index"], default="hybrid")
    parser.add_argument("--rebuild", action="store_true", help="Rebuild the SQLite vector store.")
    parser.add_argument(
        "--embedding-provider",
        choices=["local", "sentence-transformers", "openai"],
        default=None,
        help="Embedding provider. Defaults to EMBEDDING_PROVIDER or local.",
    )
    args = parser.parse_args()
    query = " ".join(args.query)

    if args.mode == "build-index":
        provider = get_embedding_provider(args.embedding_provider)
        result = {
            "vector_store": str(
                build_sqlite_vector_store(
                    rebuild=args.rebuild,
                    provider_name=args.embedding_provider,
                )
            ),
            "embedding_model": provider.name,
        }
    elif args.mode == "vector":
        result = vector_retriever(query, provider_name=args.embedding_provider)
    elif args.mode == "graph":
        result = graph_retriever(query)
    else:
        result = hybrid_retriever(query, provider_name=args.embedding_provider)

    print(result)


if __name__ == "__main__":
    main()
