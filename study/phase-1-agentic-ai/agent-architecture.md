# Agent Architecture

Phase 1의 최소 Agent는 "사용자 요청을 상태에 담고, LLM이 다음 행동을 결정하고, 필요한 도구를 실행한 뒤, 관찰 결과를 다시 LLM에 넘기는 제어 루프"로 정의한다.
일반 LLM 호출과의 차이는 단일 응답 생성이 아니라 `상태 -> 판단 -> 행동 -> 관찰 -> 재판단` 흐름을 반복한다는 점이다.
ReAct는 추론과 행동을 교차시키고, Plan-and-Solve는 계획을 먼저 세우며, Tree of Thoughts는 여러 추론 경로를 탐색한다.
현재 실습은 LangGraph로 산술 도구를 호출하는 단일 Agent를 만들고, 이후 RAG/GraphRAG Retriever를 도구로 붙일 수 있는 구조를 확인하는 데 목적이 있다.

## 목표

- Agentic AI와 일반 LLM 앱의 차이를 실행 흐름 기준으로 설명한다.
- Planner, Executor, Tool, State의 책임을 분리한다.
- Phase 2에서 Retriever 도구를 추가해도 유지될 최소 구조를 만든다.
- 도구 호출 이력과 실패 지점을 추적할 수 있게 한다.

## 구성 요소

| 구성 요소 | 역할 | 현재 실습 대응 |
| --- | --- | --- |
| User Input | 사용자의 원 요청과 제약 조건 | `HumanMessage` |
| System Prompt | Agent의 역할과 행동 범위 지정 | 산술 작업 수행 지시 |
| Planner/LLM Node | 다음에 도구를 쓸지, 바로 답할지 결정 | `llm_call` |
| Tool Registry | 호출 가능한 도구 목록과 이름 매핑 | `tools`, `tools_by_name` |
| Tool Executor | LLM이 요청한 도구를 실제 실행 | `tool_node` |
| State | 메시지 이력과 실행 횟수 보관 | `MessagesState` |
| Router | 도구 호출 여부에 따라 다음 노드 선택 | `should_continue` |
| Final Answer | 도구 관찰 결과를 반영한 최종 응답 | 마지막 AI 메시지 |

## 상태 정의

현재 상태는 최소 형태로 유지한다.

| 필드 | 의미 | 확장 방향 |
| --- | --- | --- |
| `messages` | 사용자 입력, AI 응답, 도구 관찰 결과의 누적 이력 | RAG 문서 근거, 계획 단계, 오류 메시지 추가 |
| `llm_calls` | LLM 호출 횟수 | 비용/지연 시간 측정, 무한 루프 방지 |

Phase 2 이후에는 `retrieved_docs`, `selected_retriever`, `citations`, `failure_reason` 같은 필드를 추가하면 된다.

## 실행 흐름

```mermaid
flowchart TD
    A[User Input] --> B[LLM Node]
    B --> C{Tool Call?}
    C -- Yes --> D[Tool Executor]
    D --> E[Observation]
    E --> B
    C -- No --> F[Final Answer]
```

현재 실습 코드의 흐름은 다음과 같다.

1. 사용자의 산술 요청을 `messages` 상태에 넣는다.
2. `llm_call`이 전체 메시지 이력을 보고 도구 호출 여부를 결정한다.
3. 도구 호출이 있으면 `tool_node`가 `add`, `multiply`, `divide` 중 하나를 실행한다.
4. 실행 결과를 `ToolMessage`로 상태에 추가한다.
5. LLM이 관찰 결과를 보고 최종 답을 만들면 종료한다.

## 메모

- ReAct 관점에서는 LLM의 판단과 도구 실행 결과가 메시지 이력에 남아야 디버깅이 가능하다.
- Plan-and-Solve 관점에서는 복합 요청에서 먼저 하위 작업 목록을 만들고 실행 순서를 고정하는 방식이 유리하다.
- ToT 관점에서는 가능한 계획이 여러 개이고 되돌아가기가 필요한 문제에만 탐색 비용을 쓴다.
- 현재 산술 Agent는 최소 구조 검증용이다. 실제 PoC에서는 `calculator` 대신 `vector_retriever`, `graph_retriever`, `hybrid_retriever`가 도구가 된다.
