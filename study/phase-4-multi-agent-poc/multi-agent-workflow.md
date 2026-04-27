# Multi-Agent Workflow

Phase 4의 목표는 Phase 1의 Agent 구조, Phase 2의 Vector/Graph/Hybrid Retriever, Phase 3의 Ontology/Entity Mapping을 하나의 실행 흐름으로 통합하는 것이다. 초기 PoC는 역할을 명확히 나눈 규칙 기반 workflow로 구현하고, 이후 각 역할을 LLM Agent 또는 classifier로 대체할 수 있게 한다.

## 목표 흐름

```text
User Query
 -> Intent Analyzer
 -> Planner
 -> Retrieval Router
    -> Vector Retriever
    -> Graph Retriever
    -> Hybrid Retriever
 -> Answer Generator
 -> Evidence / Citation Output
```

## Agent 역할

| Agent | 책임 | 입력 | 출력 | 실패 시 fallback |
| --- | --- | --- | --- | --- |
| `Intent Analyzer` | 질의 유형과 제약 파악 | 사용자 질의 | `query_type`, `entities`, `requires_citation` | `synthesis`로 보수적 분류 |
| `Planner` | 실행 단계 구성 | 질의, intent | 단계 목록, 필요한 retriever | 단일 `retrieve -> answer` 계획 |
| `Retrieval Router` | Vector/Graph/Hybrid 선택 | intent, plan | `selected_retriever`, 선택 이유 | Hybrid로 승격 |
| `Vector Retriever` | 문서 chunk 검색 | 질의, top-k | chunk 근거 목록 | top-k 확대 또는 Graph 보조 |
| `Graph Retriever` | 관계 경로 검색 | 질의, max-hop | path 근거 목록 | Vector 보조 |
| `Answer Generator` | 근거 기반 답변 생성 | 질의, retrieval 결과 | 답변, citation, 한계 | 근거 부족 메시지와 추가 질문 |
| `Evaluator` | KPI와 실패 유형 기록 | 실행 trace | metric row, failure tag | 수동 리뷰 큐 |

## 상태 모델

```json
{
  "query": "Phase 4 PoC는 Phase 2와 Phase 3의 어떤 산출물에 의존하는가?",
  "intent": {
    "query_type": "dependency",
    "entities": ["Phase 4 Multi-Agent PoC", "Phase 2 RAG + GraphRAG", "Phase 3 Ontology + KG"],
    "requires_citation": true
  },
  "plan": [
    "질의 유형을 dependency로 확정한다.",
    "Graph Retriever로 Phase 간 의존 경로를 찾는다.",
    "Vector Retriever로 관련 문서 근거를 보강한다.",
    "근거 경로와 문서 citation을 포함해 답변한다."
  ],
  "router": {
    "selected_retriever": "hybrid",
    "reason": "Phase 간 의존 경로와 문서 근거가 모두 필요함",
    "fallback": "vector"
  },
  "retrieval": {
    "vector": [],
    "graph": []
  },
  "answer": {
    "text": "",
    "citations": []
  },
  "metrics": {
    "latency_ms": 0,
    "citation_count": 0,
    "success": false
  }
}
```

## 상태 전이

```text
START
  -> analyze_intent
  -> create_plan
  -> route_retrieval
  -> retrieve_vector   when selected_retriever in [vector, hybrid]
  -> retrieve_graph    when selected_retriever in [graph, hybrid]
  -> generate_answer
  -> evaluate_trace
  -> END
```

## 분기 기준

| 조건 | 선택 |
| --- | --- |
| 정의, 설명, 문서 위치를 묻는 질의 | `Vector Retriever` |
| 관계, 의존성, 경로, 영향 범위를 묻는 질의 | `Graph Retriever` |
| 비교와 관계를 함께 요구하거나 citation을 명시적으로 요구 | `Hybrid Retriever` |
| 질의가 모호하지만 근거 답변이 필요 | `Hybrid Retriever` |
| Graph 결과가 비어 있음 | Vector fallback |
| Vector 결과가 top-k 모두 낮은 점수 | Graph 보조 또는 추가 질문 |

## 입력/출력 계약

### Intent Analyzer Output

```json
{
  "query_type": "definition | comparison | dependency | path | synthesis | evidence",
  "entities": ["string"],
  "requires_citation": true,
  "confidence": 0.0
}
```

### Router Output

```json
{
  "selected_retriever": "vector | graph | hybrid",
  "reason": "string",
  "fallback": "vector | graph | hybrid"
}
```

### Answer Output

```json
{
  "answer": "string",
  "citations": [
    {
      "source_path": "study/phase-2-rag-graphrag/vector-index-plan.md",
      "evidence_type": "chunk | graph_path",
      "summary": "string"
    }
  ],
  "limitations": ["string"]
}
```

## 예외 처리

- 검색 결과가 없으면 답변을 생성하지 않고 누락된 엔터티 또는 질의 범위를 명시한다.
- Graph path가 있지만 문서 근거가 없으면 `Hybrid` 재시도 후 citation 부족으로 기록한다.
- Router confidence가 낮으면 Hybrid를 선택하고, KPI에는 `ambiguous_intent` 실패 후보를 기록한다.
- citation이 하나도 없으면 `success = false`로 평가한다.
- 같은 질의에서 Vector와 Graph가 충돌하면 Answer Generator는 둘 다 제시하고 수동 검토가 필요하다고 표시한다.

## 구현 판단

- PoC에서는 각 Agent를 별도 프로세스로 나누지 않는다. 단일 CLI 안에서 단계별 함수로 분리해 trace를 남긴다.
- LLM 없이도 검증 가능하도록 Intent Analyzer와 Router는 규칙 기반으로 둔다.
- 검색 계층은 Phase 2의 `retrievers.py`를 재사용한다. 이로써 Phase 1의 tool-using agent와 Phase 4 PoC가 같은 검색 인터페이스에 연결된다.
