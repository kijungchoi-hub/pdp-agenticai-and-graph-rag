# 학습 소스 인덱스

이 저장소는 `plan`의 Phase별 학습계획서와 `data`의 Phase별 학습 자료를 함께 관리합니다.

## 사용 방법

1. [plan/study-plan.md](./plan/study-plan.md)에서 전체 로드맵을 확인합니다.
2. 현재 진행할 Phase의 상세 계획서를 읽습니다.
3. 대응하는 `data` 문서에서 공식 문서, 논문, 실습 자료를 순서대로 따라갑니다.

## Phase별 소스 문서

| Phase | 설명 | 소스 문서 |
| --- | --- | --- |
| Phase 1 | Agentic AI 개념, Agent 패턴, Planner/Executor 구조 이해 | [phase-1-agentic-ai-sources.md](./data/phase-1-agentic-ai-sources.md) |
| Phase 2 | Vector RAG, GraphRAG, Hybrid Retrieval 설계와 실습 | [phase-2-rag-graphrag-sources.md](./data/phase-2-rag-graphrag-sources.md) |
| Phase 3 | Ontology, Knowledge Graph, Entity Mapping, 정규화 규칙 | [phase-3-ontology-kg-sources.md](./data/phase-3-ontology-kg-sources.md) |
| Phase 4 | Multi-Agent Orchestration, Retrieval Router, PoC 통합 | [phase-4-multi-agent-poc-sources.md](./data/phase-4-multi-agent-poc-sources.md) |

## Phase별 산출물 폴더

| Phase | 산출물 폴더 |
| --- | --- |
| Phase 1 | [phase-1-agentic-ai](./study/phase-1-agentic-ai/README.md) |
| Phase 2 | [phase-2-rag-graphrag](./study/phase-2-rag-graphrag/README.md) |
| Phase 3 | [phase-3-ontology-kg](./study/phase-3-ontology-kg/README.md) |
| Phase 4 | [phase-4-multi-agent-poc](./study/phase-4-multi-agent-poc/README.md) |

- 산출물 인덱스: [study/README.md](./study/README.md)

## 권장 학습 흐름

- Phase 1: Agent 구조와 상태 기반 실행 흐름을 이해하고 최소 프로토타입 구현
- Phase 2: Vector RAG baseline 구축 후 GraphRAG로 확장
- Phase 3: 그래프 구조를 Ontology 기반으로 정교화
- Phase 4: Planner, Router, Retriever를 통합해 End-to-End PoC 완성

## 문서 연결

- 상위 계획서: [study-plan.md](./plan/study-plan.md)
- Phase 1 계획: [phase-1-agentic-ai.md](./plan/phase-1-agentic-ai.md)
- Phase 2 계획: [phase-2-rag-graphrag.md](./plan/phase-2-rag-graphrag.md)
- Phase 3 계획: [phase-3-ontology-kg.md](./plan/phase-3-ontology-kg.md)
- Phase 4 계획: [phase-4-multi-agent-poc.md](./plan/phase-4-multi-agent-poc.md)