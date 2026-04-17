# GraphRAG Query Examples

GraphRAG 질의는 단순 키워드 검색보다 "개념 간 관계"와 "경로 설명"이 필요한 질문에 맞춘다.

## 질의 1

질문:

> Agent 구조에서 Tool Calling은 왜 Retriever 설계로 이어지는가?

예상 경로:

```text
Concept:Tool Calling
-> TOOL_RETURNS
Tool:vector_retriever
-> DOCUMENT_DESCRIBES_CONCEPT
Document:vector-index-plan.md
```

답변 포인트:

- Tool Calling은 LLM이 외부 기능을 선택적으로 호출하는 구조다.
- Phase 2의 Retriever는 Agent가 호출할 수 있는 검색 도구가 된다.
- 따라서 산술 도구를 검증한 Phase 1 구조를 검색 도구로 교체할 수 있다.

## 질의 2

질문:

> GraphRAG는 어떤 질문에서 Vector RAG보다 유리한가?

예상 경로:

```text
Question:GraphRAG가 유리한 질의 유형
-> QUESTION_TARGETS_CONCEPT
Concept:관계 질의
-> CONCEPT_DEPENDS_ON
Concept:Knowledge Graph Schema
```

답변 포인트:

- 여러 문서/개념을 연결해야 하는 질문
- Phase와 산출물의 의존성을 묻는 질문
- 답변 경로를 설명해야 하는 질문

## 질의 3

질문:

> Phase 4 PoC를 위해 Phase 2와 Phase 3에서 준비해야 할 것은 무엇인가?

예상 경로:

```text
Phase:Phase 4 Multi-Agent PoC
<- CONCEPT_DEPENDS_ON
Concept:Retrieval Router
<- PHASE_HAS_CONCEPT
Phase:Phase 2 RAG GraphRAG
<- CONCEPT_DEPENDS_ON
Concept:Ontology
<- PHASE_HAS_CONCEPT
Phase:Phase 3 Ontology KG
```

답변 포인트:

- Phase 2에서는 Vector/Graph/Hybrid Retriever와 평가 질의셋이 필요하다.
- Phase 3에서는 Ontology, Entity Mapping, Graph Schema revision이 필요하다.
- Phase 4에서는 이 둘을 Router와 Multi-Agent workflow에 연결한다.

## 관찰 결과

- Vector 검색은 질의와 가까운 문서 조각을 찾는 데 유리하다.
- Graph 검색은 "왜 연결되는가"를 경로로 보여주는 데 유리하다.
- Hybrid 검색은 원문 근거와 관계 경로를 함께 제공하므로 PoC 답변 품질 평가에 적합하다.
