# Knowledge Graph Schema

Phase 2의 Graph Retriever는 "문서 간 관계, 개념 간 의존성, Phase 간 연결"을 질의할 수 있게 하는 검색 도구다.
Vector Retriever가 의미 유사도에 강하다면, Graph Retriever는 경로 설명과 구조적 근거에 강하다.

## 엔터티

| 엔터티 | 설명 | 예시 |
| --- | --- | --- |
| `Phase` | 학습 단계 | Phase 1 Agentic AI |
| `Concept` | 핵심 개념 | ReAct, Tool Calling, Vector RAG |
| `Document` | 저장소 문서 | `agent-architecture.md` |
| `Question` | 학습 질문 또는 평가 질의 | Agent는 언제 필요한가? |
| `Artifact` | 작성해야 할 산출물 | Agent 구조 다이어그램 |
| `Tool` | Agent가 호출할 수 있는 도구 | vector_retriever |
| `Pattern` | 문제 해결 패턴 | Workflow, Chain, Graph |
| `Risk` | 실패 유형 또는 설계 리스크 | hallucination, 단계 누락 |

## 관계

| 관계 | 방향 | 의미 |
| --- | --- | --- |
| `PHASE_HAS_CONCEPT` | Phase -> Concept | Phase에서 다루는 핵심 개념 |
| `PHASE_REQUIRES_ARTIFACT` | Phase -> Artifact | 완료 기준이 되는 산출물 |
| `DOCUMENT_DESCRIBES_CONCEPT` | Document -> Concept | 문서가 설명하는 개념 |
| `QUESTION_TARGETS_CONCEPT` | Question -> Concept | 질문이 묻는 개념 |
| `CONCEPT_DEPENDS_ON` | Concept -> Concept | 이해 선후 관계 |
| `PATTERN_APPLIES_TO` | Pattern -> Question | 패턴이 적합한 질문 유형 |
| `TOOL_RETURNS` | Tool -> Artifact | 도구가 제공하는 결과 형태 |
| `RISK_AFFECTS_PATTERN` | Risk -> Pattern | 특정 패턴에서 발생 가능한 실패 |

## 속성

| 대상 | 속성 |
| --- | --- |
| Phase | `name`, `order`, `goal`, `status` |
| Concept | `name`, `definition`, `phase`, `aliases` |
| Document | `path`, `title`, `doc_type`, `last_updated` |
| Question | `text`, `query_type`, `expected_retriever` |
| Artifact | `name`, `path`, `done_criteria` |
| Tool | `name`, `input_schema`, `output_schema` |
| Risk | `name`, `mitigation` |

## 적재 기준

초기 적재는 수동 규칙 기반으로 시작한다.

1. Markdown heading을 `Document`와 section 단위 후보로 읽는다.
2. Phase 계획서의 목표/질문/산출물을 `Phase`, `Question`, `Artifact`로 만든다.
3. 산출물 문서의 제목과 주요 heading을 `Concept` 후보로 만든다.
4. `phase-*` 경로와 링크 구조를 기반으로 `PHASE_HAS_CONCEPT`, `PHASE_REQUIRES_ARTIFACT`를 연결한다.
5. Graph Retriever는 질의 개념을 찾은 뒤 인접 노드와 경로를 반환한다.

Graph Retriever 인터페이스 초안:

```python
def graph_retriever(query: str, max_hops: int = 2) -> list[dict]:
    """Return graph paths and related documents for relationship-heavy queries."""
```

반환 형식:

```json
{
  "path": ["Question:Agent는 언제 필요한가", "Concept:Tool Calling", "Document:agent-architecture.md"],
  "reason": "질문이 Tool Calling과 상태 기반 실행 흐름을 함께 요구함",
  "source_path": "study/phase-1-agentic-ai/agent-architecture.md"
}
```

현재 구현:

- [practice/retrievers.py](./practice/retrievers.py)에 in-memory graph prototype을 추가했다.
- 초기 edge는 [practice/graph-data.json](./practice/graph-data.json)으로 분리했다.
- edge 데이터는 Phase, Tool Calling, Vector Retriever, Graph Retriever, Hybrid Retriever, Retrieval Router, Ontology, Knowledge Graph 관계를 포함한다.
- Phase 4 PoC 의존성 질의를 위해 `DEPENDS_ON` edge를 추가했다.
- 실제 graph database로 교체할 때도 `graph_retriever(query, max_hops)` 인터페이스는 유지한다.
