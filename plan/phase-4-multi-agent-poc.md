# Phase 4. Multi-Agent + Orchestration + PoC

기간: 7~8주

학습 소스: [phase-4-multi-agent-poc-sources.md](../data/phase-4-multi-agent-poc-sources.md)

## 1. Phase 목표

이 Phase의 목적은 앞선 세 Phase에서 만든 Agent 구조, Retrieval 파이프라인, Ontology/Knowledge Graph를 하나의 실행 가능한 Multi-Agent 시스템으로 통합하는 것입니다.

학습 완료 시점에는 다음을 수행할 수 있어야 합니다.

- 사용자 질의를 해석해 적절한 Retrieval 전략을 선택할 수 있다.
- Planner, Router, Retriever, Answer Generator 역할을 분리할 수 있다.
- Vector RAG와 GraphRAG를 하나의 워크플로우로 통합할 수 있다.
- PoC 수준의 End-to-End 시스템을 구현하고 KPI를 측정할 수 있다.

## 2. 핵심 학습 질문

- 어떤 기준으로 Agent를 분리해야 복잡도가 줄어드는가?
- Planner가 어떤 입력을 받아 어떤 결정을 내려야 하는가?
- Retrieval Router는 질의 유형을 어떻게 구분하는가?
- PoC에서 반드시 검증해야 하는 품질 지표는 무엇인가?

## 3. 목표 아키텍처

```text
User Query
 -> Intent Analyzer
 -> Planner
 -> Retrieval Router
    -> Vector Retriever
    -> Graph Retriever
    -> Hybrid Retriever
 -> Answer Generator
 -> Evidence / Citation Output
```

## 4. 세부 학습 범위

### Multi-Agent 구조

- 역할 분리 기준
- Agent 간 입력/출력 계약
- 상태 저장 구조
- 예외 처리와 fallback 흐름

### Orchestration

- 상태 기반 워크플로우
- Conditional routing
- Tool 실행 순서 제어
- 사용자 질의 유형 분류

### PoC 구현

- API 또는 CLI 인터페이스
- Retrieval 전략 선택 로직
- 근거 포함 답변 생성
- 평가 자동화

## 5. 주차별 상세 계획

### 7주차: Multi-Agent 설계와 Orchestration 구현

학습 목표

- Agent 역할을 분리하고 워크플로우를 상태 기반으로 재구성한다.
- Retrieval Router를 통해 Vector/Graph/Hybrid 선택 흐름을 만든다.

학습 항목

- Intent Analyzer 설계
- Planner 입력/출력 스키마 설계
- Router decision rule 정의
- 상태 저장 및 로그 추적 방식 설계

실습 과제

- Agent별 책임 정의서 작성
- 사용자 질의 분류 규칙 작성
- 간단한 state graph 또는 workflow engine 구성

완료 기준

- Multi-Agent workflow 다이어그램 작성
- Planner와 Router의 입출력 스키마 정의
- 5개 이상 질의에 대해 분기 로직 검증

### 8주차: End-to-End PoC 통합과 평가

학습 목표

- 전체 흐름을 하나의 데모 시스템으로 통합한다.
- KPI와 실패 케이스를 기준으로 품질을 점검한다.

학습 항목

- UI 또는 CLI 연결
- Answer generation with citations
- 평가셋 기반 성능 검증
- 운영 리스크와 개선 포인트 도출

실습 과제

- 사용자 질의 -> Planner -> Retrieval -> Answer 전체 경로 구현
- 질의셋으로 정확도, 응답 시간, 실패 유형 측정
- 데모 시나리오와 발표용 흐름 정리

완료 기준

- End-to-End PoC 실행 가능
- KPI 측정 결과 문서화
- 개선 backlog 작성

## 6. PoC 권장 구성

### 기능 범위

- 질의 유형 판단
- Retrieval 전략 선택
- Graph 근거 또는 문서 근거 반환
- 최종 답변과 출처 제시

### 구성 요소

- UI: Streamlit, 간단한 웹 UI, 또는 CLI
- Agent 계층: Intent Analyzer, Planner, Router, Retriever, Answer Generator
- 데이터 계층: Vector DB, Graph DB
- 평가 계층: 샘플 질의셋, 정답/근거셋

## 7. 산출물

- Multi-Agent 역할 정의서
- Workflow 다이어그램
- Retrieval Router 규칙 문서
- End-to-End PoC 코드
- 데모 시나리오 문서
- KPI 측정 리포트
- 개선 backlog

## 8. 점검 체크리스트

- Agent 역할이 과도하게 중복되지 않는가
- Planner와 Router의 책임이 분리되어 있는가
- Vector/Graph/Hybrid 선택 기준이 문서화되어 있는가
- 최종 답변에 근거와 출처를 포함하는가
- KPI와 실패 케이스를 함께 기록했는가

## 9. KPI 예시

| 항목 | 목표 |
| --- | --- |
| Retrieval 정확도 | 80% 이상 |
| Graph 질의 성공률 | 90% 이상 |
| 평균 응답 시간 | 5초 이내 |
| Citation 포함률 | 100% |
| End-to-End 시나리오 성공률 | 80% 이상 |

## 10. 예상 리스크와 대응

- Agent 수를 너무 많이 늘려 오히려 디버깅이 어려워짐
- 대응: 4~5개 역할로 고정하고 필요 시 확장

- Retrieval Router 규칙이 불명확해 일관성이 떨어짐
- 대응: 질의 유형 taxonomy와 분기 기준을 먼저 문서화

- PoC 통합 후 응답 시간이 급격히 증가
- 대응: 캐시, top-k 조정, graph query 범위 축소 적용

## 11. Phase 종료 산출 리뷰

종료 시점에 아래 질문에 답할 수 있어야 합니다.

- 왜 이 구조가 단일 Agent보다 유지보수에 유리한가?
- Retrieval 전략 선택이 실제 품질 향상에 기여했는가?
- PoC를 운영 수준으로 발전시키려면 어떤 컴포넌트를 먼저 개선해야 하는가?
