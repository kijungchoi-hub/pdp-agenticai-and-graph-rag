# Demo Scenarios

Phase 4 PoC 데모는 "질의 의도 분석 -> Router 선택 -> 검색 -> 근거 포함 답변"이 실제로 연결되는지 보여주는 데 초점을 둔다.

## 시나리오 1. 정의형 질의

| 항목 | 내용 |
| --- | --- |
| 사용자 질문 | `Agent와 일반 LLM 앱의 차이는 무엇인가?` |
| 기대 Router | `vector` |
| 시스템 흐름 | Intent Analyzer가 `definition`으로 분류하고 Vector Retriever가 Phase 1 문서를 검색한다. |
| 기대 답변 | Agent는 목표 달성을 위해 상태, 도구, 계획, 실행 루프를 갖고 일반 LLM 앱은 단일 호출 중심이라는 차이를 설명한다. |
| 성공 기준 | Phase 1의 agent architecture 또는 pattern comparison 문서를 citation으로 포함한다. |

## 시나리오 2. 관계/의존성 질의

| 항목 | 내용 |
| --- | --- |
| 사용자 질문 | `Phase 4 PoC는 어떤 Retriever에 의존하는가?` |
| 기대 Router | `graph` |
| 시스템 흐름 | Intent Analyzer가 `dependency`로 분류하고 Graph Retriever가 `Phase 4 Multi-Agent PoC -> DEPENDS_ON -> Retriever` 경로를 찾는다. |
| 기대 답변 | Phase 4 PoC가 Vector, Graph, Hybrid Retriever와 Retrieval Router에 의존한다고 경로로 설명한다. |
| 성공 기준 | 하나 이상의 graph path와 `retrieval-router-rules.md` citation을 포함한다. |

## 시나리오 3. 종합 질의

| 항목 | 내용 |
| --- | --- |
| 사용자 질문 | `GraphRAG 기반 PoC를 만들려면 무엇부터 해야 하는지 근거와 함께 설명해줘.` |
| 기대 Router | `hybrid` |
| 시스템 흐름 | Intent Analyzer가 `synthesis`와 citation 요구를 감지하고 Hybrid Retriever가 문서 chunk와 그래프 경로를 함께 반환한다. |
| 기대 답변 | Phase 1 Agent 구조, Phase 2 검색 파이프라인, Phase 3 Ontology/Mapping, Phase 4 Router/Workflow 순서로 구현 단계를 정리한다. |
| 성공 기준 | Vector citation과 graph path citation이 모두 포함된다. |

## 시나리오 4. 비교 질의

| 항목 | 내용 |
| --- | --- |
| 사용자 질문 | `Vector RAG와 GraphRAG는 어떤 질문에서 각각 유리한가?` |
| 기대 Router | `vector` 또는 `hybrid` |
| 시스템 흐름 | 비교 키워드를 감지해 문서 근거를 우선 검색하고, 관계 예시가 필요하면 graph를 보조로 사용한다. |
| 기대 답변 | Vector는 정의/문서 근거 검색에, Graph는 관계/의존성/경로 설명에 유리하다고 비교한다. |
| 성공 기준 | Phase 2 retrieval evaluation 문서를 citation으로 포함한다. |

## 시나리오 5. 실패 처리

| 항목 | 내용 |
| --- | --- |
| 사용자 질문 | `없는 시스템 X와 Phase 9의 연결을 알려줘.` |
| 기대 Router | `hybrid` |
| 시스템 흐름 | 검색 결과가 비어 있거나 낮은 신뢰도로 반환되면 Answer Generator가 근거 부족을 명시한다. |
| 기대 답변 | 현재 그래프와 문서에는 해당 엔터티 근거가 없으며, 확인 가능한 Phase와 엔터티 이름을 요청한다. |
| 성공 기준 | 근거 없는 단정 답변을 하지 않고 `success = false`, `failure = missing_evidence`로 기록한다. |
