# Ontology Definition

Phase 3의 온톨로지는 Agentic AI, RAG, GraphRAG, Multi-Agent PoC 학습 산출물을 일관된 의미 체계로 연결하기 위한 경량 모델이다. 목적은 완전한 범용 온톨로지를 만드는 것이 아니라, Retrieval Router와 Graph Retriever가 질의 의도에 맞는 근거를 찾을 수 있도록 클래스, 관계, 속성의 최소 집합을 고정하는 것이다.

## 범위

- 대상 도메인: Agentic AI 학습 로드맵, RAG/GraphRAG 설계, Ontology/KG 정교화, Multi-Agent PoC
- 주요 사용처: GraphRAG 경로 검색, Hybrid Retrieval 근거 결합, PoC KPI 평가
- 제외 범위: 조직 내부 권한 모델, 운영 배포 인프라, 실시간 사용자 프로필

## 클래스

| Class | 설명 | 예시 인스턴스 | Retrieval 기여 |
| --- | --- | --- | --- |
| `Phase` | 학습 로드맵의 큰 단계 | `Phase 1 Agentic AI`, `Phase 4 Multi-Agent PoC` | 단계 간 의존성과 산출물 추적 |
| `Concept` | 학습해야 할 핵심 개념 | `Tool Calling`, `Ontology`, `Hybrid Retrieval` | 정의형 질의와 관계형 질의의 공통 앵커 |
| `Artifact` | 학습 결과로 생성되는 문서 또는 코드 | `Agent Architecture`, `KPI Report`, `Retrieval Router Rules` | 산출물 위치와 근거 citation 제공 |
| `Component` | PoC 실행 구성 요소 | `Planner`, `Retrieval Router`, `Vector Retriever` | Multi-Agent 책임 분리와 실행 흐름 설명 |
| `Retriever` | 검색 전략을 수행하는 구성 요소 | `Vector Retriever`, `Graph Retriever`, `Hybrid Retriever` | 라우팅과 성능 비교의 핵심 대상 |
| `Document` | 원천 자료, 계획서, 학습 정리 문서 | `phase-2-rag-graphrag.md`, `vector-index-plan.md` | chunk 기반 검색과 출처 추적 |
| `QuestionType` | 질의 의도 분류 | `definition`, `dependency`, `comparison`, `synthesis` | Router decision rule의 입력 |
| `KPI` | PoC 품질 측정 지표 | `Retrieval Accuracy`, `Citation Coverage` | 평가 결과 구조화 |
| `FailureCase` | 실패 패턴 또는 개선 대상 | `ambiguous entity`, `missing citation` | 후속 backlog와 품질 개선 |

## 관계

| Relation | Domain | Range | 의미 | 예시 |
| --- | --- | --- | --- | --- |
| `produces` | `Phase` | `Artifact` | Phase가 산출물을 만든다 | `Phase 1 Agentic AI -> produces -> Agent Architecture` |
| `depends_on` | `Phase` 또는 `Component` | `Artifact` 또는 `Component` | 실행 또는 학습에 필요한 선행 요소 | `Phase 4 Multi-Agent PoC -> depends_on -> Retrieval Router` |
| `uses` | `Component` | `Concept` 또는 `Component` | 구성 요소가 개념 또는 도구를 사용한다 | `Planner -> uses -> Task Decomposition` |
| `selects` | `Component` | `Retriever` | Router가 검색 전략을 선택한다 | `Retrieval Router -> selects -> Graph Retriever` |
| `supports` | `Retriever` | `Retriever` | 검색기가 상위 전략을 보완한다 | `Vector Retriever -> supports -> Hybrid Retriever` |
| `improves` | `Concept` 또는 `Artifact` | `Component` | 품질 개선에 기여한다 | `Ontology -> improves -> Graph Retriever` |
| `enables` | `Artifact` 또는 `Concept` | `Component` | 실행 가능한 기능을 가능하게 한다 | `Knowledge Graph -> enables -> Graph Retriever` |
| `evaluated_by` | `Component` 또는 `Phase` | `KPI` | 지표로 평가된다 | `Phase 4 Multi-Agent PoC -> evaluated_by -> Citation Coverage` |
| `has_failure_case` | `Component` 또는 `Retriever` | `FailureCase` | 알려진 실패 패턴을 가진다 | `Graph Retriever -> has_failure_case -> ambiguous entity` |
| `cites` | `Artifact` | `Document` | 산출물이 근거 문서를 참조한다 | `KPI Report -> cites -> phase-4 plan` |

## 속성

| Property | 적용 Class | 타입 | 설명 |
| --- | --- | --- | --- |
| `canonical_id` | 전체 | string | 중복 병합 기준이 되는 안정적 ID |
| `name` | 전체 | string | 표시명 |
| `aliases` | `Concept`, `Component`, `Retriever` | list[string] | 동의어, 약어, 영문/국문 변형 |
| `description` | 전체 | string | 한 문장 정의 |
| `source_path` | `Artifact`, `Document`, 관계 | string | 근거 파일 경로 |
| `phase` | `Artifact`, `Concept`, `Component` | string | 주요 소속 Phase |
| `status` | `Artifact`, `KPI`, `FailureCase` | enum | `planned`, `implemented`, `validated`, `backlog` |
| `confidence` | 관계, 매핑 결과 | float | 자동 추출 또는 수동 검증 신뢰도 |
| `query_type` | `QuestionType` | enum | `definition`, `comparison`, `dependency`, `path`, `synthesis`, `evidence` |

## 제약 조건

- 모든 노드에는 `canonical_id`, `name`, `source_path`를 가능한 한 부여한다.
- `selects` 관계의 range는 반드시 `Retriever` 클래스여야 한다.
- `depends_on` 관계는 순환을 허용하지 않는다. 순환 후보는 설계 의존이 아니라 상호 참조로 분리한다.
- `Artifact`는 최소 하나 이상의 `Phase`와 연결되어야 한다.
- `Retriever`는 하나 이상의 `QuestionType` 또는 Router 규칙과 연결되어야 한다.
- `confidence < 0.7`인 자동 매핑은 Graph Retriever의 기본 근거로 사용하지 않고 Hybrid 결과의 보조 근거로만 사용한다.

## 설계 판단

- `Phase`, `Artifact`, `Component`를 분리했다. Phase는 학습 순서, Artifact는 산출물, Component는 실행 구조를 설명하므로 질의 의도가 다르다.
- `Retriever`를 `Component`의 하위 개념처럼 다루되 별도 클래스로 둔다. Router의 선택 대상이 명확해야 KPI와 실패 분석을 검색 전략별로 집계할 수 있다.
- RDF/OWL 수준의 엄격한 추론보다 Property Graph 친화적 모델을 우선했다. 현재 PoC는 로컬 JSON edge와 Python Retriever로 검증하므로 구현 부담을 낮추는 쪽이 적합하다.

## 검증 질문

- "Phase 4 PoC는 어떤 Phase 2 산출물에 의존하는가?"
- "Ontology는 Graph Retriever 품질을 어떻게 개선하는가?"
- "Retrieval Router는 어떤 기준으로 Vector, Graph, Hybrid를 선택하는가?"
- "Citation 포함률이 낮을 때 어떤 컴포넌트를 개선해야 하는가?"
