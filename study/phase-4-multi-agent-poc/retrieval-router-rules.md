# Retrieval Router Rules

Retrieval Router는 사용자 질의를 보고 Vector, Graph, Hybrid 중 어떤 검색 경로를 쓸지 결정한다.
초기 구현은 규칙 기반으로 시작하고, 로그를 쌓은 뒤 LLM Router나 classifier로 확장한다.

## 질의 유형

| 유형 | 예시 | 기본 선택 |
| --- | --- | --- |
| 정의/설명 | Agentic AI란 무엇인가? | Vector |
| 비교 | Workflow와 Graph의 차이는? | Vector |
| 관계/의존성 | Phase 2 결과가 Phase 4에 어떻게 쓰이는가? | Graph |
| 경로 설명 | Tool Calling이 Retriever와 어떻게 연결되는가? | Graph |
| 종합 답변 | GraphRAG PoC를 만들려면 무엇부터 해야 하는가? | Hybrid |
| 근거 요구 | 관련 문서 경로를 함께 알려줘 | Hybrid |

## Vector 선택 기준

Vector를 선택하는 경우:

- 질문이 하나의 개념 정의나 문서 섹션을 묻는다.
- 원문 표현과 의미적으로 가까운 chunk가 답이 된다.
- 경로 설명보다 정확한 문장 근거가 중요하다.

예시:

```text
Agent와 일반 LLM 앱의 차이는 무엇인가?
Task decomposition 예제는 어디에 있는가?
```

## Graph 선택 기준

Graph를 선택하는 경우:

- 질문이 두 개 이상의 개념 관계를 묻는다.
- Phase, Artifact, Tool 사이의 의존성을 찾아야 한다.
- 답변에 "A -> B -> C" 형태의 경로 설명이 필요하다.

예시:

```text
Tool Calling은 Retriever 설계와 어떻게 연결되는가?
Phase 4 PoC는 Phase 2와 Phase 3의 어떤 산출물에 의존하는가?
```

## Hybrid 선택 기준

Hybrid를 선택하는 경우:

- 개념 설명과 관계 경로가 모두 필요하다.
- 답변에 citation과 구조적 근거를 함께 제공해야 한다.
- Vector 또는 Graph 단독 결과가 부족할 가능성이 높다.

예시:

```text
GraphRAG 기반 PoC를 만들기 위한 전체 작업 순서를 문서 근거와 함께 설명해줘.
Agent 구조에서 검색 도구를 붙일 때 어떤 설계 결정을 해야 하는가?
```

Router 로그 필드:

```json
{
  "query": "...",
  "selected_retriever": "hybrid",
  "reason": "질문이 개념 설명과 Phase 간 의존성을 함께 요구함",
  "fallback": "vector"
}
```
