# Terminology Glossary

Phase 3 이후의 그래프와 PoC 문서에서 같은 개념을 같은 이름으로 참조하기 위한 용어집이다.

| Canonical Name | 동의어/약어 | Class | 메모 |
| --- | --- | --- | --- |
| Agentic AI | 에이전틱 AI, Agent 시스템 | `Concept` | 목표를 위해 계획, 도구 사용, 상태 갱신을 수행하는 LLM 기반 구조 |
| LLM App | 일반 LLM 앱, 단일 프롬프트 앱 | `Concept` | 상태 기반 제어 루프가 없는 호출 중심 애플리케이션 |
| Planner | 계획기, 계획 생성기 | `Component` | 사용자 요청을 실행 가능한 단계로 분해 |
| Executor | 실행기, Tool Executor | `Component` | 계획 단계에 맞는 도구 실행 |
| Tool Calling | 도구 호출, function calling | `Concept` | 외부 기능을 구조화된 호출로 사용하는 방식 |
| Task Decomposition | 작업 분해, 서브태스크 분리 | `Concept` | 복합 요청을 순서 있는 하위 작업으로 나눔 |
| Vector Retriever | Vector RAG, 벡터 검색기 | `Retriever` | chunk embedding 기반 검색 |
| Graph Retriever | GraphRAG 검색기, 그래프 검색기 | `Retriever` | 엔터티와 관계 경로 기반 검색 |
| Hybrid Retriever | Hybrid RAG, 혼합 검색 | `Retriever` | Vector와 Graph 결과를 함께 사용 |
| Retrieval Router | 검색 라우터, Router | `Component` | 질의 유형에 따라 검색 전략 선택 |
| Ontology | 온톨로지, 의미 모델 | `Concept` | 클래스, 관계, 속성의 의미 체계 |
| Knowledge Graph | KG, 지식 그래프 | `Artifact` 또는 `Concept` | 엔터티와 관계를 저장한 그래프 |
| Entity Mapping | 엔터티 매핑, entity resolution | `Concept` | 원천 표현을 canonical entity에 연결 |
| Canonical ID | 표준 ID, 정규 ID | `Property` | 중복 병합 기준 |
| Citation | 출처, 근거, evidence | `Concept` | 답변이 참조한 문서 또는 그래프 경로 |
| Citation Coverage | 출처 포함률, 근거 포함률 | `KPI` | 답변 중 출처가 포함된 비율 |
| Retrieval Accuracy | 검색 정확도, top-k hit rate | `KPI` | 기대 근거가 검색 결과에 포함된 비율 |
| Graph Query Success Rate | 그래프 질의 성공률 | `KPI` | 관계/경로 질의가 유효 경로를 반환한 비율 |
| End-to-End Success Rate | E2E 성공률, 시나리오 성공률 | `KPI` | 전체 데모 질의가 기대 답변과 근거를 반환한 비율 |
| Missing Citation | 근거 누락, 출처 누락 | `FailureCase` | 답변은 있으나 검증 가능한 근거가 없음 |
| Ambiguous Entity | 엔터티 모호성, 중복 엔터티 | `FailureCase` | 동일 표현이 여러 canonical 후보로 갈라짐 |
| Routing Error | 라우팅 오류, 잘못된 검색 전략 | `FailureCase` | 질의 유형과 맞지 않는 Retriever 선택 |

## 명명 규칙

- 문서 제목과 파일명은 영어 canonical name을 우선 사용한다.
- UI 또는 설명 문장에서는 한국어 표현을 허용하되, 그래프 노드명은 canonical name으로 저장한다.
- 약어는 첫 등장 시 풀어 쓰고 이후 약어를 허용한다. 예: `Knowledge Graph (KG)`.
- KPI는 단위와 계산식을 `kpi-report.md`에 별도로 기록한다.
