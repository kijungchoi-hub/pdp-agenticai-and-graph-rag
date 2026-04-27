# KPI Report

이 리포트는 Phase 4 PoC가 학습용 통합 시스템으로 충분히 동작하는지 측정하기 위한 기준과 초기 측정 결과를 기록한다. 초기 결과는 로컬 규칙 기반 Router와 Phase 2 표준 라이브러리 Retriever를 기준으로 한다.

## 측정 환경

- 인터페이스: CLI
- LLM/API 의존성: 없음
- 검색 구현: `study/phase-2-rag-graphrag/practice/retrievers.py`
- Vector 저장소: `study/phase-2-rag-graphrag/practice/vector-index.sqlite`
- 그래프 데이터: `study/phase-2-rag-graphrag/practice/graph-data.json`
- 평가 질의: `practice/eval-queries.jsonl`의 5개 시나리오

## KPI 정의

| 항목 | 계산식 | 목표 |
| --- | --- | --- |
| Retrieval 정확도 | 기대 source 또는 graph path가 top-k 결과에 포함된 질의 수 / 전체 질의 수 | 80% 이상 |
| Graph 질의 성공률 | 관계/의존성 질의 중 graph path가 1개 이상 반환된 비율 | 90% 이상 |
| 평균 응답 시간 | CLI 질의별 end-to-end latency 평균 | 5초 이내 |
| Citation 포함률 | citation이 1개 이상 포함된 성공 답변 비율 | 100% |
| End-to-End 시나리오 성공률 | 의도 분류, 검색, 답변, citation 조건을 모두 만족한 비율 | 80% 이상 |

## 초기 측정 결과

| 시나리오 | 기대 Router | 실제 Router | Citation | 결과 | 메모 |
| --- | --- | --- | --- | --- | --- |
| Agent vs LLM App 정의 | vector | vector | 포함 | 성공 | Phase 1 문서 chunk 반환 |
| Phase 4 Retriever 의존성 | graph | graph | 포함 | 성공 | graph path 반환 |
| GraphRAG PoC 구현 순서 | hybrid | hybrid | 포함 | 성공 | vector와 graph 근거 결합 |
| Vector RAG vs GraphRAG 비교 | vector/hybrid | vector | 포함 | 성공 | 문서 기반 비교에 충분 |
| 존재하지 않는 Phase 9 질의 | hybrid | hybrid | 제한적 | 부분 성공 | 근거 부족을 명시해야 함 |

## 자동 평가 집계

실행 명령:

```powershell
python study\phase-4-multi-agent-poc\practice\evaluate_poc.py --pretty
```

| KPI | 목표 | 초기값 | 판정 |
| --- | --- | --- | --- |
| Router 정확도 | >= 80% | 5/5 = 100% | 통과 |
| Retrieval 정확도 | >= 80% | 5/5 = 100% | 통과 |
| Graph 질의 성공률 | >= 90% | 1/1 = 100% | 통과 |
| 평균 응답 시간 | <= 5초 | 10.43ms | 통과 |
| Citation 포함률 | 100% | 4/4 성공 답변 = 100% | 통과 |
| End-to-End 시나리오 성공률 | >= 80% | 5/5 = 100% | 통과 |

저장된 리포트:

- [evaluation-report.md](./reports/evaluation-report.md)
- [evaluation-report.json](./reports/evaluation-report.json)
- [evaluation-cases.csv](./reports/evaluation-cases.csv)

## Embedding Provider 비교

실행 명령:

```powershell
python study\phase-2-rag-graphrag\practice\compare_embeddings.py --providers local sentence-transformers --rebuild --pretty
```

| Provider | Retrieval 정확도 | E2E 성공률 | 평균 응답 시간 | 해석 |
| --- | --- | --- | --- | --- |
| `local-hash-embedding-v1` | 100% | 100% | 12.01ms | 작은 고정 평가셋에서는 키워드성 해시 embedding이 더 안정적 |
| `sentence-transformers/all-MiniLM-L6-v2` | 80% | 80% | 3453.97ms | 의미 검색은 동작하지만 현재 평가셋의 기대 source와 한 케이스가 불일치 |

세부 결과:

- [embedding-comparison.md](./reports/embedding-comparison.md)
- [embedding-comparison.json](./reports/embedding-comparison.json)

## 실패 및 개선 backlog

| 실패 유형 | 원인 | 개선 |
| --- | --- | --- |
| `missing_evidence` | 없는 엔터티 질의에서 retriever가 유사 문서를 반환할 수 있음 | entity confidence threshold와 "근거 부족" 판정 강화 |
| `ambiguous_intent` | 비교 질의가 문맥에 따라 vector 또는 hybrid 모두 가능 | Router reason과 fallback 로그를 평가셋에 저장 |
| `weak_semantic_search` | 해시 embedding은 의미 검색 품질이 제한적 | 실제 embedding model과 reranker로 교체 가능한 인터페이스 유지 |

## 해석

현재 PoC는 학습 산출물 통합 검증에는 충분하다. 다만 production-grade RAG로 보기에는 embedding 품질, entity extraction 자동화, answer generation 품질 검증이 부족하다. 다음 개선 순서는 실제 embedding 도입, canonical graph schema 반영, 평가 자동화 스크립트 확장이다.
