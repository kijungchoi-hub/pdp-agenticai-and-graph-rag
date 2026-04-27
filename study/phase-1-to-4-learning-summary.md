# Phase 1~4 Learning Summary

이 문서는 Phase 1부터 Phase 4까지의 학습 결과물을 한 번에 확인하기 위한 최종 인덱스다.

## Phase 1. Agentic AI

핵심 결론:

- Agent는 단일 LLM 호출이 아니라 목표, 상태, 계획, 도구 실행, 관찰 결과를 순환적으로 다루는 시스템이다.
- Planner와 Executor를 분리하면 계획 품질과 실행 실패 처리를 독립적으로 개선할 수 있다.
- Tool Calling은 계산, 검색, 그래프 탐색처럼 LLM 외부의 결정적 기능을 연결하는 인터페이스다.

산출물:

- [Agent 구조 설계](./phase-1-agentic-ai/agent-architecture.md)
- [Agent 패턴 비교](./phase-1-agentic-ai/agent-pattern-comparison.md)
- [Task Decomposition 예제](./phase-1-agentic-ai/task-decomposition-examples.md)
- [단일 Agent 실습](./phase-1-agentic-ai/practice/README.md)

## Phase 2. RAG + GraphRAG

핵심 결론:

- Vector RAG는 정의, 설명, 문서 근거 검색에 강하다.
- GraphRAG는 관계, 의존성, 경로 설명, 다단계 추론 질의에서 강하다.
- Hybrid Retrieval은 문서 citation과 그래프 path를 함께 요구하는 질의의 기본 선택지다.

산출물:

- [Vector Index 계획](./phase-2-rag-graphrag/vector-index-plan.md)
- [Knowledge Graph Schema](./phase-2-rag-graphrag/knowledge-graph-schema.md)
- [GraphRAG 질의 예제](./phase-2-rag-graphrag/graphrag-query-examples.md)
- [Retrieval 평가](./phase-2-rag-graphrag/retrieval-evaluation.md)
- [검색 실습 코드](./phase-2-rag-graphrag/practice/README.md)

## Phase 3. Ontology + Knowledge Graph

핵심 결론:

- Ontology는 그래프 저장 구조가 아니라 의미 모델이다.
- Canonical ID, alias, class, relation 제약이 없으면 GraphRAG는 중복 엔터티와 모호한 edge 때문에 빠르게 품질이 떨어진다.
- Phase 4 Router와 Evaluator가 그래프를 활용하려면 `QuestionType`, `Retriever`, `KPI`, `FailureCase`까지 모델에 포함하는 편이 유리하다.

산출물:

- [Ontology 정의서](./phase-3-ontology-kg/ontology-definition.md)
- [Entity Mapping Rules](./phase-3-ontology-kg/entity-mapping-rules.md)
- [Terminology Glossary](./phase-3-ontology-kg/terminology-glossary.md)
- [Graph Schema Revision](./phase-3-ontology-kg/graph-schema-revision.md)

## Phase 4. Multi-Agent + PoC

핵심 결론:

- Multi-Agent 분리는 프로세스를 많이 만드는 것이 아니라 책임과 입출력 계약을 명확히 하는 것이다.
- 초기 PoC는 Intent Analyzer, Planner, Retrieval Router, Retriever, Answer Generator, Evaluator의 함수형 workflow로 충분하다.
- KPI는 답변 품질만 보지 말고 Router 선택, citation 포함률, graph path 반환 여부, 실패 유형까지 같이 기록해야 한다.

산출물:

- [Multi-Agent Workflow](./phase-4-multi-agent-poc/multi-agent-workflow.md)
- [Retrieval Router Rules](./phase-4-multi-agent-poc/retrieval-router-rules.md)
- [Demo Scenarios](./phase-4-multi-agent-poc/demo-scenarios.md)
- [KPI Report](./phase-4-multi-agent-poc/kpi-report.md)
- [PoC Checklist](./phase-4-multi-agent-poc/poc-checklist.md)
- [End-to-End PoC CLI](./phase-4-multi-agent-poc/practice/README.md)

## 실행 순서

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py --mode hybrid "Tool Calling과 Retriever는 어떻게 연결되는가?"
python study\phase-4-multi-agent-poc\practice\poc_cli.py --pretty "Phase 4 PoC는 어떤 Retriever에 의존하는가?"
```

## 최종 판단

현재 저장소는 학습 소스, 계획, 개념 정리, 설계 문서, 로컬 검색 실습, End-to-End PoC까지 연결된 상태다. 다음 단계는 로컬 해시 embedding을 실제 embedding/vector DB로 교체하고, `graph-data.json`을 Phase 3의 canonical schema로 확장하는 것이다.

업데이트: `graph-data.json`은 canonical node/edge schema로 확장했고, Phase 2 검색기는 SQLite vector store를 사용하도록 바뀌었다. 외부 embedding 패키지가 없는 현재 환경에서는 deterministic local embedding을 유지하되, vector 저장과 검색 인터페이스는 교체 가능한 형태로 분리했다.
