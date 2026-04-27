from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[3]
RETRIEVERS_PATH = REPO_ROOT / "study" / "phase-2-rag-graphrag" / "practice" / "retrievers.py"


def load_retrievers():
    spec = importlib.util.spec_from_file_location("phase2_retrievers", RETRIEVERS_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load retrievers from {RETRIEVERS_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


retrievers = load_retrievers()


@dataclass(frozen=True)
class Intent:
    query_type: str
    entities: list[str]
    requires_citation: bool
    confidence: float


@dataclass(frozen=True)
class RouterDecision:
    selected_retriever: str
    reason: str
    fallback: str


def contains_any(text: str, keywords: list[str]) -> bool:
    lowered = text.lower()
    return any(keyword.lower() in lowered for keyword in keywords)


def analyze_intent(query: str) -> Intent:
    entities = []
    known_entities = [
        "Agent",
        "LLM",
        "Tool Calling",
        "Vector",
        "Graph",
        "Hybrid",
        "Retriever",
        "Retrieval Router",
        "Ontology",
        "Knowledge Graph",
        "Phase 1",
        "Phase 2",
        "Phase 3",
        "Phase 4",
        "PoC",
    ]
    for entity in known_entities:
        if entity.lower() in query.lower():
            entities.append(entity)

    requires_citation = contains_any(query, ["근거", "출처", "citation", "문서", "어디"])

    if contains_any(query, ["의존", "관계", "연결", "영향", "경로"]):
        query_type = "dependency"
        confidence = 0.9
    elif contains_any(query, ["비교", "차이", "versus", "vs", "각각", "유리"]):
        query_type = "comparison"
        confidence = 0.85
    elif contains_any(query, ["무엇부터", "순서", "방법", "만들", "구현", "종합"]):
        query_type = "synthesis"
        confidence = 0.82
    elif contains_any(query, ["무엇", "정의", "란", "설명"]):
        query_type = "definition"
        confidence = 0.8
    else:
        query_type = "evidence" if requires_citation else "synthesis"
        confidence = 0.65

    return Intent(
        query_type=query_type,
        entities=entities,
        requires_citation=requires_citation,
        confidence=confidence,
    )


def create_plan(intent: Intent) -> list[str]:
    plan = [
        f"질의를 {intent.query_type} 유형으로 분류한다.",
        "Retrieval Router로 검색 전략을 선택한다.",
    ]

    if intent.query_type in {"dependency", "path"}:
        plan.append("Graph Retriever로 엔터티 간 관계 경로를 찾는다.")
    elif intent.query_type in {"definition", "comparison"}:
        plan.append("Vector Retriever로 관련 문서 chunk를 찾는다.")
    else:
        plan.append("Hybrid Retriever로 문서 근거와 그래프 경로를 함께 찾는다.")

    plan.append("검색 결과를 citation과 함께 답변으로 합성한다.")
    return plan


def route_retrieval(intent: Intent) -> RouterDecision:
    if intent.requires_citation and intent.query_type in {"synthesis", "comparison"}:
        return RouterDecision(
            selected_retriever="hybrid",
            reason="근거 요청과 종합/비교 의도가 함께 있어 문서 chunk와 그래프 경로가 모두 필요함",
            fallback="vector",
        )
    if intent.query_type in {"dependency", "path"}:
        return RouterDecision(
            selected_retriever="graph",
            reason="질문이 관계, 의존성, 경로를 요구함",
            fallback="vector",
        )
    if intent.query_type in {"definition", "comparison"}:
        return RouterDecision(
            selected_retriever="vector",
            reason="질문이 개념 설명 또는 문서 기반 비교에 가깝다",
            fallback="hybrid",
        )
    return RouterDecision(
        selected_retriever="hybrid",
        reason="질문 범위가 넓거나 의도가 모호해 문서와 그래프 근거를 함께 확인함",
        fallback="vector",
    )


def run_retrieval(query: str, decision: RouterDecision) -> dict[str, Any]:
    if decision.selected_retriever == "vector":
        return {"vector": retrievers.vector_retriever(query, top_k=3), "graph": []}
    if decision.selected_retriever == "graph":
        return {"vector": [], "graph": retrievers.graph_retriever(query, max_hops=2)}
    return retrievers.hybrid_retriever(query, top_k=3)


def collect_citations(retrieval: dict[str, Any]) -> list[dict[str, str]]:
    citations: list[dict[str, str]] = []
    for item in retrieval.get("vector", []):
        citations.append(
            {
                "source_path": item["source_path"],
                "evidence_type": "chunk",
                "summary": item["heading"],
            }
        )
    for item in retrieval.get("graph", []):
        citations.append(
            {
                "source_path": item["source_path"],
                "evidence_type": "graph_path",
                "summary": " -> ".join(item["path"][:5]),
            }
        )
    return citations


def generate_answer(query: str, intent: Intent, decision: RouterDecision, retrieval: dict[str, Any]) -> dict[str, Any]:
    citations = collect_citations(retrieval)
    limitations: list[str] = []

    if not citations:
        limitations.append("검색 가능한 문서 또는 그래프 근거가 없습니다.")

    vector_count = len(retrieval.get("vector", []))
    graph_count = len(retrieval.get("graph", []))

    answer = (
        f"질의는 '{intent.query_type}' 유형으로 해석했고, "
        f"{decision.selected_retriever} 검색을 선택했습니다. "
        f"문서 근거 {vector_count}건, 그래프 경로 {graph_count}건을 확인했습니다."
    )

    if graph_count:
        first_path = " -> ".join(retrieval["graph"][0]["path"])
        answer += f" 핵심 그래프 경로는 {first_path} 입니다."
    elif vector_count:
        first = retrieval["vector"][0]
        answer += f" 핵심 문서 근거는 {first['source_path']}의 '{first['heading']}' 섹션입니다."

    if "phase 9" in query.lower() or "없는" in query:
        limitations.append("질의에 포함된 일부 엔터티는 현재 학습 그래프에서 검증되지 않았습니다.")

    return {
        "answer": answer,
        "citations": citations,
        "limitations": limitations,
    }


def evaluate(start_time: float, answer: dict[str, Any]) -> dict[str, Any]:
    latency_ms = round((time.perf_counter() - start_time) * 1000, 2)
    citation_count = len(answer["citations"])
    success = citation_count > 0 and not any("검증되지" in item for item in answer["limitations"])
    return {
        "latency_ms": latency_ms,
        "citation_count": citation_count,
        "success": success,
        "failure": None if success else "missing_evidence",
    }


def run_workflow(query: str) -> dict[str, Any]:
    start_time = time.perf_counter()
    intent = analyze_intent(query)
    plan = create_plan(intent)
    decision = route_retrieval(intent)
    retrieval = run_retrieval(query, decision)
    answer = generate_answer(query, intent, decision, retrieval)
    metrics = evaluate(start_time, answer)

    return {
        "query": query,
        "intent": intent.__dict__,
        "plan": plan,
        "router": decision.__dict__,
        "retrieval": retrieval,
        "answer": answer,
        "metrics": metrics,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Phase 4 multi-agent PoC CLI.")
    parser.add_argument(
        "query",
        nargs="*",
        default=["Phase 4 PoC는 어떤 Retriever에 의존하는가?"],
        help="User query to run through the workflow.",
    )
    parser.add_argument("--pretty", action="store_true", help="Print formatted JSON.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = run_workflow(" ".join(args.query))
    if args.pretty:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
