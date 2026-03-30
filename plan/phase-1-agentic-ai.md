# Phase 1. Agentic AI 이해

기간: 1~2주

학습 소스: [phase-1-agentic-ai-sources.md](../data/phase-1-agentic-ai-sources.md)

## 1. Phase 목표

이 Phase의 목적은 "LLM을 호출하는 코드"와 "Agent 시스템"의 차이를 명확히 이해하고, Planner/Executor 구조를 가진 최소 Agent를 직접 구현하는 것입니다.

학습 완료 시점에는 다음을 설명할 수 있어야 합니다.

- Agentic AI의 정의와 일반적인 LLM 앱의 차이
- Workflow, Chain, Graph 구조의 차이와 적용 기준
- Planner, Executor, Tool의 역할 분리 방식
- Task Decomposition이 필요한 상황과 실패 패턴

## 2. 핵심 학습 질문

- Agent는 언제 필요한가?
- 단일 프롬프트 기반 처리와 상태 기반 Agent의 차이는 무엇인가?
- Tool calling은 어떤 문제를 해결하는가?
- Planner가 너무 많은 책임을 가지면 어떤 문제가 생기는가?

## 3. 세부 학습 범위

### 개념

- Agentic AI 기본 개념
- ReAct, Plan-and-Execute, Tool-using Agent 패턴
- State, Memory, Tool, Control Loop 개념
- Single Agent와 Multi-Agent의 차이

### 설계

- Agent 역할 정의
- 상태 전이 설계
- 오류 처리와 재시도 전략
- 관찰 가능성: 로그, 추적, intermediate step 기록

### 구현

- Python 기반 최소 Agent 구조
- 프롬프트 기반 Task 분해
- Tool abstraction 설계
- 실행 결과를 상태에 반영하는 루프 구현

## 4. 주차별 상세 계획

### 1주차: Agent 구조 이해와 최소 개념 정리

학습 목표

- Agent의 구성요소를 분해해서 설명할 수 있다.
- Workflow, Chain, Graph의 차이를 실제 예시로 구분할 수 있다.

학습 항목

- Agentic AI 개념 정리
- ReAct, Planner/Executor, Tool Calling 패턴 비교
- LangGraph 또는 CrewAI의 기본 구조 파악
- 상태 기반 실행 흐름 도식화

실습 과제

- 사용자 요청을 3~5개 서브태스크로 분해하는 프롬프트 작성
- "계획 생성 -> 도구 선택 -> 실행 -> 결과 정리" 흐름을 Mermaid 또는 텍스트 다이어그램으로 문서화
- 간단한 calculator/search stub tool을 포함한 prototype 설계

완료 기준

- Agent 구조 다이어그램 1개 작성
- Agent 패턴 비교표 1개 작성
- Task decomposition 예제 3건 작성

### 2주차: 단일 Agent 프로토타입 구현

학습 목표

- Planner/Executor 구조의 최소 실행 가능한 Agent를 구현한다.
- 상태와 실행 결과를 추적할 수 있도록 로그를 남긴다.

학습 항목

- Python 프로젝트 구조 설계
- Tool interface 정의
- Planner prompt와 Executor prompt 분리
- 실패 처리와 fallback 응답 설계

실습 과제

- 단일 Agent CLI 프로토타입 구현
- 사용자 질의를 받아 계획을 생성하고 도구를 순차 실행
- 실행 이력과 최종 답변을 분리 출력

완료 기준

- Python 기반 최소 Agent 코드 동작
- 입력/계획/실행/출력 로그 확인 가능
- 샘플 질의 5건 이상 테스트

## 5. 권장 실습 과제

### 실습 A. Task Decomposition Agent

목표

- 복합 요청을 서브태스크로 분리하는 Planner 구현

입력 예시

- "신규 고객 불만 데이터를 요약하고, 주요 원인을 분류하고, 후속 대응안을 제안해줘"

기대 결과

- 하위 작업 목록
- 각 작업별 필요한 도구 또는 입력
- 최종 합성 순서

### 실습 B. Tool-Using Agent

목표

- Agent가 계산기, 문서 조회, 검색 stub을 선택적으로 사용하도록 구현

필수 포인트

- 도구 선택 이유를 상태에 남길 것
- 도구 실패 시 재시도 또는 우회 로직을 둘 것

## 6. 추천 자료와 도구

### 도구

- LangGraph
- CrewAI
- Python 3.11 이상
- Jupyter 또는 간단한 CLI 환경

### 문서화 항목

- Agent 역할 정의서
- 상태 전이 다이어그램
- 프롬프트 초안 및 개선 이력

## 7. 산출물

- Agent 구조 다이어그램
- Agent 패턴 비교표
- Task Decomposition 프롬프트 초안
- 단일 Agent 프로토타입 코드
- 테스트 입력/출력 예시 문서

## 8. 점검 체크리스트

- Agent와 일반 LLM 호출의 차이를 설명할 수 있는가
- Workflow, Chain, Graph를 사례와 함께 구분할 수 있는가
- Planner와 Executor의 책임을 분리했는가
- Tool 호출 이력과 상태 변경을 추적할 수 있는가
- 실패 사례를 최소 2개 이상 정리했는가

## 9. 예상 리스크와 대응

- 프롬프트에 과도하게 의존하는 구조
- 대응: 상태와 도구 인터페이스를 먼저 고정

- Planner가 지나치게 많은 결정을 수행함
- 대응: 계획 생성과 실행 결정을 분리

- 실습이 개념 나열로 끝남
- 대응: 2주차 내 동작하는 CLI 프로토타입 반드시 구현

## 10. Phase 종료 산출 리뷰

종료 시점에 아래 질문에 답할 수 있어야 합니다.

- 왜 이 문제를 Agent 구조로 풀어야 하는가?
- 어떤 상태를 저장해야 다음 단계 확장이 쉬운가?
- 이후 RAG/GraphRAG를 붙일 때 현재 구조에서 무엇을 재사용할 수 있는가?
