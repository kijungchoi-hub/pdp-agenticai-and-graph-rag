# Entity Mapping Rules

이 문서는 문서에서 추출된 명사구와 관계 표현을 Phase 3 온톨로지의 클래스와 canonical entity로 매핑하는 규칙이다. 목표는 같은 개념이 여러 이름으로 저장되어 GraphRAG 검색 품질이 떨어지는 문제를 줄이는 것이다.

## 매핑 대상

| 원천 표현 유형 | 예시 | 대상 Class |
| --- | --- | --- |
| Phase명 | `Phase 1`, `Agentic AI 단계`, `멀티 에이전트 PoC` | `Phase` |
| 개념명 | `Tool Calling`, `Task Decomposition`, `Ontology` | `Concept` |
| 산출물명 | `Agent 구조 다이어그램`, `KPI 리포트`, `Router 규칙 문서` | `Artifact` |
| 실행 구성 요소 | `Planner`, `Executor`, `Answer Generator` | `Component` |
| 검색 전략 | `Vector RAG`, `GraphRAG`, `Hybrid Retrieval` | `Retriever` 또는 `Concept` |
| 평가 지표 | `검색 정확도`, `Citation 포함률`, `응답 시간` | `KPI` |
| 실패 패턴 | `엔터티 중복`, `근거 누락`, `라우팅 오류` | `FailureCase` |

## Canonical ID 규칙

Canonical ID는 영문 소문자와 하이픈을 사용한다.

| Class | 형식 | 예시 |
| --- | --- | --- |
| `Phase` | `phase-{n}-{slug}` | `phase-4-multi-agent-poc` |
| `Concept` | `concept-{slug}` | `concept-tool-calling` |
| `Artifact` | `artifact-{slug}` | `artifact-retrieval-router-rules` |
| `Component` | `component-{slug}` | `component-planner` |
| `Retriever` | `retriever-{slug}` | `retriever-hybrid` |
| `KPI` | `kpi-{slug}` | `kpi-citation-coverage` |
| `FailureCase` | `failure-{slug}` | `failure-missing-citation` |

## 정규화 규칙

1. 대소문자는 구분하지 않는다.
2. 공백, 밑줄, 하이픈 차이는 같은 후보로 본다.
3. `RAG`, `GraphRAG`, `KG`, `PoC`, `KPI` 같은 약어는 용어집의 canonical name으로 확장한다.
4. 한국어 설명형 표현은 가장 가까운 canonical name으로 매핑한다. 예: `근거 포함률` -> `Citation Coverage`.
5. 파일명과 문서 제목이 모두 있는 경우 파일명을 `source_path`, 문서 제목을 `name`으로 저장한다.
6. Phase 번호가 포함된 표현은 Phase 매핑을 우선한다. 예: `4단계 PoC` -> `phase-4-multi-agent-poc`.
7. 검색 전략 이름이 구성 요소로 쓰이면 `Retriever`, 학습 개념으로 쓰이면 `Concept`도 함께 부여할 수 있다.

## 관계 매핑 규칙

| 원문 패턴 | 관계 | 예시 |
| --- | --- | --- |
| `A가 B를 생성한다`, `A 산출물은 B` | `produces` | `Phase 2 -> produces -> Knowledge Graph Schema` |
| `A는 B에 의존한다`, `A에는 B가 필요하다` | `depends_on` | `Phase 4 PoC -> depends_on -> Hybrid Retriever` |
| `A가 B를 사용한다`, `A에 B를 붙인다` | `uses` | `Agent Architecture -> uses -> Tool Calling` |
| `A가 B를 선택한다` | `selects` | `Retrieval Router -> selects -> Graph Retriever` |
| `A가 B를 개선한다` | `improves` | `Ontology -> improves -> Graph Retriever` |
| `A가 B를 가능하게 한다` | `enables` | `Knowledge Graph -> enables -> Graph Retriever` |
| `A를 B로 평가한다` | `evaluated_by` | `PoC -> evaluated_by -> Retrieval Accuracy` |

## 예외 처리

- 같은 문자열이 `Concept`와 `Component` 모두로 해석될 수 있으면 문맥 동사를 본다. `구현한다`, `호출한다`, `입출력`과 함께 나오면 `Component`를 우선한다.
- `GraphRAG`는 방법론 전체를 말하면 `Concept`, 실행 검색기를 말하면 `Retriever`로 매핑한다.
- 원천 문서에 근거 경로가 없으면 `source_path = "unknown"`으로 두지 않는다. 매핑 후보에서 제외하고 검토 큐에 넣는다.
- 두 canonical 후보의 점수가 비슷하면 병합하지 않는다. `needs_review = true`로 표시하고 수동 판단한다.
- 한글 번역어가 불안정한 용어는 영문 canonical name을 우선한다. 예: `근거 인용`, `출처`, `citation` -> `Citation`.

## 매핑 예시

| 원문 표현 | Canonical Entity | Class | 근거 |
| --- | --- | --- | --- |
| `Agent 구조` | `Agent Architecture` | `Artifact` | `study/phase-1-agentic-ai/agent-architecture.md` |
| `계획 생성기` | `Planner` | `Component` | `study/phase-4-multi-agent-poc/multi-agent-workflow.md` |
| `검색 라우터` | `Retrieval Router` | `Component` | `study/phase-4-multi-agent-poc/retrieval-router-rules.md` |
| `혼합 검색` | `Hybrid Retriever` | `Retriever` | `study/phase-2-rag-graphrag/retrieval-evaluation.md` |
| `개체 정규화` | `Entity Normalization` | `Concept` | `study/phase-3-ontology-kg/ontology-definition.md` |
| `출처 포함률` | `Citation Coverage` | `KPI` | `study/phase-4-multi-agent-poc/kpi-report.md` |

## 검토 메모

- 초기 PoC에서는 자동 추출보다 수동 정의 edge를 신뢰한다.
- 추출 후보는 바로 그래프에 넣지 않고 `canonical_id`, `class`, `source_path`, `confidence`가 모두 채워진 뒤 적재한다.
- 충돌이 반복되는 용어는 `terminology-glossary.md`에 alias를 추가한 뒤 재매핑한다.
