# Vector Index Plan

Phase 2의 Vector Retriever는 "질문과 의미적으로 가까운 문서 조각을 빠르게 찾는 baseline"이다.
Graph Retriever와 비교할 수 있도록 동일 문서셋, 동일 질의셋, 동일 답변 형식을 기준으로 설계한다.

## 문서셋

초기 문서셋은 저장소 내부 학습 자료로 제한한다.

| 문서군 | 경로 | 목적 |
| --- | --- | --- |
| Phase 계획서 | `plan/phase-*.md` | 학습 목표, 완료 기준, 질문 유형 검색 |
| 학습 소스 | `data/phase-*-sources.md` | 참고 자료와 읽기 우선순위 검색 |
| Phase 1 산출물 | `study/phase-1-agentic-ai/*.md` | Agent 구조와 패턴 질문 대응 |
| Phase 2 산출물 | `study/phase-2-rag-graphrag/*.md` | RAG/GraphRAG 설계 질문 대응 |
| Phase 3 산출물 | `study/phase-3-ontology-kg/*.md` | 온톨로지/엔터티 매핑 질문 대응 |
| Phase 4 산출물 | `study/phase-4-multi-agent-poc/*.md` | Multi-Agent PoC 질문 대응 |

PDF 원문은 첫 baseline에서는 제외한다. Markdown 기반 검색 품질을 먼저 확인한 뒤, 필요하면 PDF 텍스트 추출을 별도 파이프라인으로 추가한다.

## Chunking 전략

| 항목 | 기준 |
| --- | --- |
| 기본 단위 | Markdown heading 기반 section chunk |
| 권장 크기 | 300~800 tokens |
| overlap | 50~100 tokens |
| metadata | `source_path`, `phase`, `heading`, `chunk_index`, `doc_type` |
| 제외 대상 | 템플릿만 있는 빈 섹션, 생성물, `.venv`, 캐시 |

이 저장소의 문서는 heading 구조가 명확하므로 고정 길이보다 heading 기반 chunking이 해석과 citation에 유리하다.

## Embedding 전략

| 항목 | 기준 |
| --- | --- |
| 입력 텍스트 | `heading + body`를 합친 chunk |
| 모델 | OpenAI 또는 로컬 embedding 중 하나로 시작 |
| 저장 형식 | vector, 원문 chunk, metadata를 함께 보관 |
| 재색인 조건 | 문서 본문 변경, chunking 규칙 변경, embedding 모델 변경 |

초기 PoC는 모델 교체 가능성을 위해 embedding 생성부와 vector store 저장부를 분리한다.

## 인덱싱 메모

Vector Retriever 인터페이스 초안:

```python
def vector_retriever(query: str, top_k: int = 5) -> list[dict]:
    """Return semantically similar chunks with score and metadata."""
```

반환 형식:

```json
{
  "content": "...",
  "score": 0.82,
  "source_path": "study/phase-1-agentic-ai/agent-architecture.md",
  "heading": "실행 흐름",
  "phase": "phase-1-agentic-ai"
}
```

성공 기준:

- 질문과 직접 관련된 문서가 top 3 안에 들어온다.
- 답변 생성 시 `source_path`와 `heading`을 citation으로 사용할 수 있다.
- Graph Retriever와 비교할 수 있도록 동일 질의셋에서 결과를 저장한다.

현재 구현:

- [practice/retrievers.py](./practice/retrievers.py)에 표준 라이브러리 기반 로컬 hash embedding index를 추가했다.
- Markdown heading 단위 chunking과 `source_path`, `heading`, `phase`, `doc_type` metadata 반환을 구현했다.
- 외부 embedding API 없이도 `embed_text -> build_vector_index -> cosine_similarity` 흐름을 검증할 수 있다.
- 운영용 embedding model로 교체할 때도 `vector_retriever(query, top_k)` 인터페이스는 유지한다.
