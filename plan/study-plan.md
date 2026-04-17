# Agentic AI & GraphRAG 학습 로드맵

이 문서는 저장소 전체를 `학습소스 -> 계획 -> 학습(실습포함)` 순서로 따라갈 수 있도록 정리한 상위 로드맵입니다.
실행 방식은 기존의 `data / plan / study` 구조를 유지하면서 `질문 정의 -> 짧은 조사 -> 학습/실습 -> 회고` 반복을 기본으로 합니다.

## 최종 목표

- Agentic AI의 핵심 구조와 패턴을 설명할 수 있다.
- Vector RAG와 GraphRAG의 차이와 적용 기준을 설명할 수 있다.
- Ontology와 Knowledge Graph를 설계하고 Retrieval 품질 개선에 연결할 수 있다.
- Planner, Router, Retriever, Answer Generator를 포함한 PoC를 구현할 수 있다.

## 4단계 흐름

| 단계 | 질문 | 주 사용 문서 | 결과물 |
| --- | --- | --- | --- |
| 학습소스 | 무엇을 읽어야 하는가 | `data/*-sources.md` | 참고문헌, 읽기 목록 |
| 계획 | 무엇을 어떤 순서로 학습할 것인가 | `plan/phase-*.md` | 주차별 계획, 체크리스트 |
| 학습(실습포함) | 무엇을 이해하고 어떻게 검증할 것인가 | `study` 내 설계 문서와 practice/PoC 문서 | 개념 문서, 설계 문서, 평가 결과 |

## 추천 진행 순서

### 1. 학습소스

각 Phase의 참고 문서를 먼저 훑으며 범위를 잡습니다.

- [Phase 1 소스](../data/phase-1-agentic-ai-sources.md)
- [Phase 2 소스](../data/phase-2-rag-graphrag-sources.md)
- [Phase 3 소스](../data/phase-3-ontology-kg-sources.md)
- [Phase 4 소스](../data/phase-4-multi-agent-poc-sources.md)

### 2. 계획

Phase 계획서를 순서대로 읽고, 각 주차의 완료 기준을 체크합니다.

| Phase | 기간 | 초점 | 계획 문서 |
| --- | --- | --- | --- |
| Phase 1 | 1~2주 | Agentic AI 개념, Planner/Executor, 단일 Agent | [phase-1-agentic-ai.md](./phase-1-agentic-ai.md) |
| Phase 2 | 3~4주 | Vector RAG, GraphRAG, Hybrid Retrieval | [phase-2-rag-graphrag.md](./phase-2-rag-graphrag.md) |
| Phase 3 | 5~6주 | Ontology, Entity Mapping, Knowledge Graph 정교화 | [phase-3-ontology-kg.md](./phase-3-ontology-kg.md) |
| Phase 4 | 7~8주 | Multi-Agent Orchestration, Router, End-to-End PoC | [phase-4-multi-agent-poc.md](./phase-4-multi-agent-poc.md) |

### 3. 학습(설계 포함)

학습 내용이 문서형 설계 산출물로 바뀌는 핵심 지점입니다.

| 설계 영역 | 우선 문서 |
| --- | --- |
| Agent 구조 | [agent-architecture.md](../study/phase-1-agentic-ai/agent-architecture.md) |
| Agent 패턴 비교 | [agent-pattern-comparison.md](../study/phase-1-agentic-ai/agent-pattern-comparison.md) |
| Graph 스키마 | [knowledge-graph-schema.md](../study/phase-2-rag-graphrag/knowledge-graph-schema.md) |
| Ontology 정의 | [ontology-definition.md](../study/phase-3-ontology-kg/ontology-definition.md) |
| Entity Mapping | [entity-mapping-rules.md](../study/phase-3-ontology-kg/entity-mapping-rules.md) |
| Multi-Agent Workflow | [multi-agent-workflow.md](../study/phase-4-multi-agent-poc/multi-agent-workflow.md) |
| Retrieval Routing | [retrieval-router-rules.md](../study/phase-4-multi-agent-poc/retrieval-router-rules.md) |

### 4. 학습(실습 포함)

실습은 아래처럼 작은 단위에서 통합으로 진행합니다.

1. [Phase 1 practice](../study/phase-1-agentic-ai/practice/README.md)로 단일 Agent를 실행합니다.
2. Phase 2 문서 기준으로 Vector RAG baseline과 GraphRAG 예제를 만듭니다.
3. Phase 3 규칙으로 엔터티와 그래프 의미 체계를 정리합니다.
4. Phase 4 문서 기준으로 Multi-Agent PoC와 KPI 검증을 마무리합니다.

## 학습 효율을 높이는 운영 방식

| 단계 | 폴더 | 해야 할 일 |
| --- | --- | --- |
| 질문 정의 | `plan` | 답해야 할 질문과 완료 기준 작성 |
| 학습소스 확인 | `data` | 자료 3~5개만 읽고 요약 |
| 학습 정리 | `study` | 개념 정리와 비교표 작성 |
| 설계 | `study` | 구조와 규칙 설계 |
| 실습 | `study` | 1시간 이내 최소 예제 구현 |
| 회고 | `study` | 실패 사례와 다음 질문 기록 |

질문 중심 상세 계획은 [question-driven-study-plan.md](./question-driven-study-plan.md)에서 이어집니다.

## 단계별 산출물

| 단계 | 대표 산출물 |
| --- | --- |
| 학습소스 | 논문 요약, 공식 문서 링크, 참고 자료 목록 |
| 계획 | 주차별 계획, 핵심 질문, 완료 기준 |
| 학습(실습포함) | Agent 구조도, Graph Schema, CLI 프로토타입, 데모 시나리오, KPI 리포트 |

## Definition of Done

- Agentic AI와 일반 LLM 앱의 차이를 설명할 수 있다.
- 질의 유형별로 Vector RAG, GraphRAG, Hybrid Retrieval 적용 기준을 제시할 수 있다.
- 도메인 Ontology와 Entity Mapping 규칙을 문서화할 수 있다.
- Planner, Router, Retriever, Answer Generator가 연결된 PoC를 실행할 수 있다.
- 데모 시나리오, 체크리스트, KPI 결과를 함께 제시할 수 있다.
