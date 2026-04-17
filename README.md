# Agentic AI & GraphRAG 학습 프로젝트

이 저장소는 Agentic AI와 GraphRAG를 `학습소스 -> 계획 -> 학습(실습포함)` 흐름으로 익히고, 최종적으로 PoC까지 연결하기 위한 프로젝트입니다.
구조는 `data = 학습소스`, `plan = 계획`, `study = 학습(실습포함)`으로 운영합니다.

## 추천 학습 방식

신규 기술은 긴 선형 과정보다 짧은 반복 루프로 학습하는 편이 효율적입니다.

1. 질문을 먼저 정의합니다.
2. 필요한 자료만 조사합니다.
3. 비교표나 설계 문서로 개념을 구조화합니다.
4. 1시간 내 끝나는 최소 실습으로 검증합니다.
5. 막힌 점과 개선점을 회고에 남깁니다.

이 루프는 기존 3개 폴더 안에서 아래처럼 운영합니다.

| 폴더 | 역할 |
| --- | --- |
| `data` | 질문별로 읽을 자료, 소스 정리, 리서치 메모 |
| `plan` | 질문 중심 계획, 주차별 목표, 완료 기준 |
| `study` | 개념 정리, 비교표, 설계 문서, 실습 결과, 회고 |

## 프로젝트 흐름

| 단계 | 목적 | 주로 보는 폴더 | 핵심 결과 |
| --- | --- | --- | --- |
| 1. 학습소스 | 개념, 논문, 공식 문서 조사 | `data` | 참고 소스 목록, 읽기 우선순위 |
| 2. 계획 | 학습 질문, 순서, 완료 기준 정의 | `plan` | 계획 문서, 체크리스트 |
| 3. 학습(실습포함) | 개념 정리, 설계, 프로토타입, PoC | `study` | 개념 문서, 설계 문서, 실습 결과 |

## 권장 학습 경로

### 1. 학습소스

아래 문서부터 읽으면서 전체 범위를 잡습니다.

- [Agentic AI 소스](./data/phase-1-agentic-ai-sources.md)
- [RAG + GraphRAG 소스](./data/phase-2-rag-graphrag-sources.md)
- [Ontology + KG 소스](./data/phase-3-ontology-kg-sources.md)
- [Multi-Agent PoC 소스](./data/phase-4-multi-agent-poc-sources.md)

### 2. 계획

상위 로드맵과 Phase 계획서를 기준으로 학습 범위를 정리합니다.

- [전체 학습 로드맵](./plan/study-plan.md)
- [Phase 1. Agentic AI](./plan/phase-1-agentic-ai.md)
- [Phase 2. RAG + GraphRAG](./plan/phase-2-rag-graphrag.md)
- [Phase 3. Ontology + Knowledge Graph](./plan/phase-3-ontology-kg.md)
- [Phase 4. Multi-Agent + PoC](./plan/phase-4-multi-agent-poc.md)

### 3. 학습(설계 포함)

학습 결과를 설계 산출물로 연결할 때는 아래 문서를 우선 봅니다.

- Agent 구조: [agent-architecture.md](./study/phase-1-agentic-ai/agent-architecture.md)
- Agent 패턴 비교: [agent-pattern-comparison.md](./study/phase-1-agentic-ai/agent-pattern-comparison.md)
- Graph 스키마 초안: [knowledge-graph-schema.md](./study/phase-2-rag-graphrag/knowledge-graph-schema.md)
- 온톨로지 정의: [ontology-definition.md](./study/phase-3-ontology-kg/ontology-definition.md)
- 엔터티 매핑 규칙: [entity-mapping-rules.md](./study/phase-3-ontology-kg/entity-mapping-rules.md)
- 멀티 에이전트 워크플로우: [multi-agent-workflow.md](./study/phase-4-multi-agent-poc/multi-agent-workflow.md)
- Retrieval Router 규칙: [retrieval-router-rules.md](./study/phase-4-multi-agent-poc/retrieval-router-rules.md)

### 4. 학습(실습 포함)

작게 시작해서 통합하는 순서로 진행합니다.

1. [Phase 1 practice](./study/phase-1-agentic-ai/practice/README.md)로 단일 Agent 프로토타입을 실행합니다.
2. Vector RAG와 GraphRAG 문서를 따라 검색 구조를 확장합니다.
3. Ontology와 Mapping 규칙으로 그래프 품질을 정리합니다.
4. [Phase 4 산출물](./study/phase-4-multi-agent-poc/README.md)을 기준으로 End-to-End PoC를 완성합니다.

## 폴더 구조

```text
.
|-- data/   # 학습소스: 논문, 공식 문서, 참고 링크
|-- plan/   # 계획: 학습 질문, 목표, 로드맵
|-- study/  # 학습(실습포함): 개념 정리, 설계, 실습 결과
```

## 단계와 Phase 매핑

| 흐름 단계 | 연결 Phase |
| --- | --- |
| 학습소스 | Phase 1 ~ Phase 4의 `data` 문서 |
| 계획 | Phase 1 ~ Phase 4의 `plan` 문서 |
| 학습(실습포함) | Phase 1 ~ Phase 4의 `study` 문서와 practice/PoC 산출물 |

## 바로 시작하기

- 전체 흐름을 먼저 보려면: [plan/study-plan.md](./plan/study-plan.md)
- 질문 중심 커리큘럼으로 시작하려면: [plan/question-driven-study-plan.md](./plan/question-driven-study-plan.md)
- 리서치 운영 원칙을 보려면: [data/README.md](./data/README.md)
- 학습 산출물만 모아 보려면: [study/README.md](./study/README.md)
- 가장 먼저 실습해 보려면: [study/phase-1-agentic-ai/practice/README.md](./study/phase-1-agentic-ai/practice/README.md)
