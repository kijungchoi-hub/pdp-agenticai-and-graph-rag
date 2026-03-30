# Phase 2. RAG + GraphRAG

기간: 3~4주

학습 소스: [phase-2-rag-graphrag-sources.md](../data/phase-2-rag-graphrag-sources.md)

## 1. Phase 목표

이 Phase의 목적은 문서 기반 검색 시스템을 Vector RAG로 먼저 구현한 뒤, 관계형 질의와 다단계 추론을 위해 GraphRAG 구조를 확장하는 것입니다.

학습 완료 시점에는 다음을 수행할 수 있어야 합니다.

- 문서를 Chunking, Embedding, Indexing, Retrieval 흐름으로 처리할 수 있다.
- GraphRAG가 필요한 질의 유형을 분류할 수 있다.
- Entity/Relation 추출 결과를 이용해 기본 Knowledge Graph를 생성할 수 있다.
- Vector Retrieval과 Graph Retrieval의 장단점을 비교할 수 있다.

## 2. 핵심 학습 질문

- Vector RAG만으로 해결되지 않는 질문은 어떤 유형인가?
- GraphRAG는 관계, 경로, 근거를 어떻게 더 잘 다루는가?
- Chunk 기반 검색과 Entity/Subgraph 기반 검색은 언제 각각 유리한가?
- Hybrid Retrieval은 어떤 규칙으로 선택하는가?

## 3. 세부 학습 범위

### Vector RAG

- 문서 수집 및 정제
- Chunking 전략
- Embedding 모델 선택
- Vector DB 구성
- Top-k 검색과 reranking
- Hybrid Search 기본 개념

### GraphRAG

- Entity Extraction
- Relation Extraction
- Entity Resolution
- Graph Schema 설계
- Subgraph Retrieval
- Multi-hop reasoning

### 평가

- 검색 정확도 측정
- 질의 유형별 성능 비교
- 근거 문서와 근거 그래프의 설명 가능성 비교

## 4. 주차별 상세 계획

### 3주차: Vector RAG 구축

학습 목표

- 문서에서 검색 가능한 벡터 인덱스를 구성한다.
- Chunk 품질과 검색 품질의 상관관계를 확인한다.

학습 항목

- Chunk size, overlap 설계
- Embedding 모델 선택 기준
- Vector DB 인덱싱
- Top-k retrieval, metadata filtering, reranking

실습 과제

- 도메인 문서셋 20~50건 준비
- 문서 -> Chunk -> Embedding -> Index 파이프라인 구현
- 질의셋 10~20건으로 Retrieval 결과 평가

완료 기준

- 기본 Vector RAG 파이프라인 동작
- 검색 결과와 근거 chunk 저장
- 검색 실패 사례 분석표 작성

### 4주차: GraphRAG 확장

학습 목표

- 문서에서 엔터티와 관계를 추출해 그래프를 구성한다.
- 다단계 관계 질의에 대해 그래프 기반 검색을 실험한다.

학습 항목

- Entity/Relation extraction 방식 비교
- Graph DB 모델링
- 질의 유형별 Vector/Graph/Hybrid 선택 기준
- Subgraph retrieval 및 근거 경로 출력

실습 과제

- 문서 -> Entity -> Relation -> Graph 생성 파이프라인 구현
- Neo4j 등 Graph DB에 노드/엣지 적재
- 멀티홉 질의 5건 이상 설계 후 결과 비교

완료 기준

- 최소 1개 도메인에 대한 Knowledge Graph 구축
- GraphRAG 질의 예제 5건 이상 동작
- Vector RAG 대비 장단점 비교 문서 작성

## 5. 권장 실습 시나리오

### 실습 A. Vector RAG Baseline

목표

- 기본 검색 성능의 기준선을 만든다.

필수 산출

- 인덱싱 스크립트
- 질의셋
- Retrieval 결과 표

### 실습 B. GraphRAG Prototype

목표

- 특정 엔터티 중심 질의에서 그래프 기반 탐색의 효용을 검증한다.

질의 예시

- "A 제품과 관련된 장애 원인과 영향을 받은 조직은 무엇인가?"
- "B 문서에서 언급된 시스템 의존 관계를 따라가면 어떤 서비스가 연결되는가?"

## 6. 기술 선택 가이드

### 권장 스택 예시

- Vector 저장소: Elasticsearch, FAISS, Chroma 중 1개
- Graph 저장소: Neo4j
- 문서 처리: Python, pandas, langchain 계열 도구 또는 직접 구현

### 선택 기준

- 문서 검색 중심이면 Vector RAG부터 구축
- 관계 질의와 경로 설명이 중요하면 GraphRAG 확장
- 실시간성보다 설명 가능성이 중요하면 Graph 기반 근거를 우선 검토

## 7. 산출물

- 문서 전처리 기준서
- Chunking 정책 문서
- Vector Index 구축 결과
- Entity/Relation 추출 결과 샘플
- Knowledge Graph 초안
- GraphRAG 질의 예제
- Retrieval 비교 평가표

## 8. 점검 체크리스트

- Chunking 기준을 합리적으로 설명할 수 있는가
- Vector RAG 실패 케이스를 정리했는가
- 엔터티와 관계 추출 기준을 문서화했는가
- GraphRAG가 더 적합한 질의를 분류했는가
- Hybrid 전략 초안을 만들었는가

## 9. 예상 리스크와 대응

- Entity 추출 품질이 낮아 그래프 신뢰도가 떨어짐
- 대응: 수동 검증용 샘플셋을 만들어 정밀도 우선 점검

- 그래프를 너무 크게 설계해 초기 실험이 느려짐
- 대응: 하나의 좁은 도메인과 10~20개 핵심 엔터티로 시작

- Retrieval 평가가 감각적 비교로 끝남
- 대응: 질의셋과 정답 기준을 명시적으로 기록

## 10. Phase 종료 산출 리뷰

종료 시점에 아래 질문에 답할 수 있어야 합니다.

- 어떤 질의는 Vector RAG가 충분하고, 어떤 질의는 GraphRAG가 필요한가?
- Retrieval 품질을 좌우한 핵심 변수는 무엇이었는가?
- 다음 Phase에서 Ontology를 도입하면 그래프 품질이 어떻게 좋아질 수 있는가?
