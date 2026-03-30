# Agentic AI Platform 학습 계획서

Agentic AI Platform, GraphRAG, Ontology 기반 지식 시스템을 8주 내에 학습하고 PoC까지 연결하기 위한 상위 계획서입니다.

상세 학습 내용은 Phase별 문서로 분리했습니다.

## 목표

- Agentic AI의 핵심 개념과 아키텍처를 설명할 수 있다.
- Vector RAG와 GraphRAG의 차이와 적용 기준을 설명할 수 있다.
- Ontology와 Knowledge Graph를 직접 설계하고 매핑 규칙을 정의할 수 있다.
- Multi-Agent 기반 Retrieval/Planning 흐름을 구현할 수 있다.
- 최소 기능의 End-to-End PoC를 완성할 수 있다.

## Definition of Done

- Agent 역할, 상태, 도구 호출 흐름을 다이어그램으로 설명할 수 있다.
- 질의 유형에 따라 Vector RAG, GraphRAG, Hybrid 전략을 선택하는 기준을 제시할 수 있다.
- 도메인 온톨로지 초안, 엔터티 매핑 규칙, 그래프 스키마를 작성할 수 있다.
- Planner, Retrieval Router, Answer Generator를 포함한 PoC를 구현할 수 있다.
- 성능, 정확도, 운영 리스크를 포함한 검증 결과를 정리할 수 있다.

## 전체 로드맵

| Phase | 기간 | 주제 | 상세 문서 | 학습 소스 |
| --- | --- | --- | --- | --- |
| Phase 1 | 1~2주 | Agentic AI 개념 및 기초 구현 | [phase-1-agentic-ai.md](./phase-1-agentic-ai.md) | [phase-1-agentic-ai-sources.md](../data/phase-1-agentic-ai-sources.md) |
| Phase 2 | 3~4주 | Vector RAG와 GraphRAG 설계/구현 | [phase-2-rag-graphrag.md](./phase-2-rag-graphrag.md) | [phase-2-rag-graphrag-sources.md](../data/phase-2-rag-graphrag-sources.md) |
| Phase 3 | 5~6주 | Ontology와 Knowledge Graph 정교화 | [phase-3-ontology-kg.md](./phase-3-ontology-kg.md) | [phase-3-ontology-kg-sources.md](../data/phase-3-ontology-kg-sources.md) |
| Phase 4 | 7~8주 | Multi-Agent Orchestration 및 PoC 통합 | [phase-4-multi-agent-poc.md](./phase-4-multi-agent-poc.md) | [phase-4-multi-agent-poc-sources.md](../data/phase-4-multi-agent-poc-sources.md) |

## Phase별 핵심 산출물

- Phase 1: Agent 구조 다이어그램, 단일 Agent 프로토타입, Task Decomposition 예제
- Phase 2: 문서 전처리 파이프라인, Vector Index, GraphRAG 질의 흐름, 평가 케이스
- Phase 3: Ontology 정의서, Graph Schema, Entity Mapping Rule, 용어 정규화 정책
- Phase 4: Planner/Router 기반 Multi-Agent Workflow, End-to-End PoC, KPI 측정 결과

## 최종 PoC 구성

| 영역 | 구성 |
| --- | --- |
| UI | 간단한 Chat UI 또는 CLI |
| Agent | Intent Analyzer, Planner, Retrieval Router, Answer Generator |
| RAG | Vector Retriever + Graph Retriever |
| Ontology | 최소 도메인 개념 모델 |
| Storage | Vector DB + Graph DB |
| Evaluation | 정답셋 기반 품질 검증 |

## KPI 초안

| 항목 | 목표 |
| --- | --- |
| Retrieval 정확도 | 80% 이상 |
| Graph 질의 성공률 | 90% 이상 |
| 응답 시간 | 5초 이내 |
| PoC 완성도 | End-to-End 동작 |

## 리스크와 대응

| 리스크 | 대응 |
| --- | --- |
| Graph 모델링 난이도 | 작은 도메인으로 시작하고 점진 확장 |
| Ontology 과설계 | Class/Relation 최소 집합부터 정의 |
| Agent 복잡도 증가 | 역할 단위 분리와 상태 명세 우선 |
| 성능 저하 | Hybrid Retrieval과 캐시 전략 병행 |

## 권장 진행 방식

1. 각 Phase 문서를 순서대로 수행한다.
2. 매주 말에 산출물과 체크리스트를 기준으로 학습 완료 여부를 점검한다.
3. Phase별 학습 소스 문서에서 공식 문서와 논문을 병행해서 읽는다.
4. Phase 4 종료 시점에 PoC 데모, 문서, 평가 결과를 함께 정리한다.
