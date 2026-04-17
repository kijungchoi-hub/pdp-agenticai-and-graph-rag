# Retrieval Evaluation

Vector, Graph, Hybrid Retriever를 같은 질의셋으로 비교하기 위한 평가 초안이다.
실제 인덱스 구현 전에는 기대 결과와 판단 기준을 먼저 고정한다.

## 평가 질의셋

| ID | 질의 | 기대 Retriever | 이유 |
| --- | --- | --- | --- |
| Q1 | Agent와 일반 LLM 앱의 차이는 무엇인가? | Vector | 특정 문서 섹션의 설명 검색 |
| Q2 | Tool Calling은 Phase 2의 Retriever 설계와 어떻게 연결되는가? | Hybrid | Agent 개념과 Retriever 도구 연결 필요 |
| Q3 | GraphRAG가 Vector RAG보다 나은 질의 유형은 무엇인가? | Graph | 관계/경로 설명 필요 |
| Q4 | Phase 4 PoC를 완료하려면 어떤 산출물이 필요한가? | Graph | Phase와 Artifact 관계 탐색 |
| Q5 | divide by zero 같은 도구 실패는 어떻게 처리해야 하는가? | Vector | 실습 기록과 실패 처리 섹션 검색 |

## Vector 결과

평가 기준:

- top 3 문서가 질문 키워드와 의미적으로 맞는가?
- chunk 하나만 읽어도 답변 초안을 만들 수 있는가?
- citation으로 사용할 `source_path`, `heading`이 명확한가?

예상 강점:

- 개념 설명, 정의, 비교표 검색
- 문장 유사도가 높은 질문

예상 약점:

- 여러 Phase와 산출물 사이의 의존 관계
- "A가 B와 어떻게 연결되는가" 유형의 경로 질의

프로토타입 실행 결과:

- `study/phase-2-rag-graphrag/practice/retrievers.py --mode vector "Agent와 일반 LLM 앱의 차이는?"` 실행 성공
- 로컬 hash embedding index로 `retrieval-router-rules.md`, `retrieval-evaluation.md` 등이 상위 결과로 반환됨
- 외부 embedding API 없이도 embedding index 인터페이스와 metadata 형식은 검증됨

## Graph 결과

평가 기준:

- 개념, 문서, 산출물 사이의 경로가 설명 가능한가?
- 반환 경로가 답변의 근거가 되는가?
- 잘못 연결된 alias나 중복 개념이 없는가?

예상 강점:

- Phase 간 의존성
- 개념 관계와 적용 기준
- PoC 산출물 추적

예상 약점:

- 원문 문장 수준의 세부 설명
- 그래프에 없는 새 표현이나 긴 자연어 질문

프로토타입 실행 결과:

- `--mode graph "Phase 4 PoC는 어떤 Retriever에 의존하는가?"` 실행 성공
- `Phase 4 Multi-Agent PoC -> DEPENDS_ON -> Retrieval Router/Hybrid Retriever/Vector Retriever/Graph Retriever` 경로가 반환됨
- 일반 토큰에 끌려 잘못된 seed가 잡히는 문제를 줄이기 위해 graph seed용 generic token filtering을 추가함
- graph edge는 `practice/graph-data.json`으로 분리해 코드 변경 없이 관계를 관리할 수 있게 함

## Hybrid 결과

Hybrid 전략:

1. Router가 질의 유형을 분류한다.
2. 정의/설명형은 Vector를 먼저 실행한다.
3. 관계/의존성/경로형은 Graph를 먼저 실행한다.
4. 답변 생성 전에 두 결과의 `source_path`를 합쳐 중복을 제거한다.

성공 기준:

- Vector의 원문 근거와 Graph의 관계 경로가 함께 제시된다.
- 단일 Retriever보다 citation 누락이 줄어든다.
- Router 선택 이유가 로그에 남는다.

프로토타입 실행 결과:

- `--mode hybrid "Tool Calling과 Retriever는 어떻게 연결되는가?"` 실행 성공
- Vector 결과는 `graphrag-query-examples.md`, `retrieval-router-rules.md`를 반환함
- Graph 결과는 `Tool Calling -> EXTENDS_TO -> Vector Retriever/Graph Retriever` 경로를 반환함
- Phase 1 Agent의 LangChain tool로 `vector_search`, `graph_search`, `hybrid_search`를 연결해 tool-calling 경로에서도 검증함

## 개선 포인트

- 평가 질의별 정답 문서와 정답 경로를 gold set으로 고정한다.
- `top_k`, chunk 크기, graph hop 수를 바꿔 재현 가능한 비교표를 만든다.
- 실패 유형을 `missed_document`, `wrong_relation`, `over_broad_chunk`, `no_citation`으로 분류한다.
