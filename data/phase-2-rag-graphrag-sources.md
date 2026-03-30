# Phase 2 학습 소스

대상 문서: [phase-2-rag-graphrag.md](../plan/phase-2-rag-graphrag.md)

## 학습 목적

Vector RAG의 기본 파이프라인을 구축하고, GraphRAG가 필요한 질의 유형과 그래프 기반 retrieval의 장단점을 이해하기 위한 자료 모음입니다.

## 권장 학습 순서

1. Embedding과 semantic search 기본 개념을 익힌다.
2. Vector RAG baseline을 먼저 구현한다.
3. GraphRAG 개념과 그래프 검색 흐름을 확장한다.
4. Vector, Graph, Hybrid 전략을 비교 평가한다.

## 공식 문서

- OpenAI Embeddings Guide: https://platform.openai.com/docs/guides/embeddings
- OpenAI Embeddings API Reference: https://platform.openai.com/docs/api-reference/embeddings
- Elastic Semantic Search Docs: https://www.elastic.co/docs/solutions/search/semantic-search
- Elastic Hybrid Search Docs: https://www.elastic.co/guide/en/elasticsearch/reference/current/semantic-text-hybrid-search.html
- Neo4j Cypher Docs: https://neo4j.com/docs/cypher/
- Neo4j GraphAcademy: https://graphacademy.neo4j.com/

## 핵심 논문 및 개념 자료

- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks: https://arxiv.org/abs/2005.11401
- From Local to Global: A Graph RAG Approach to Query-Focused Summarization: https://arxiv.org/abs/2404.16130
- Microsoft GraphRAG 소개: https://www.microsoft.com/en-us/research/blog/graphrag-new-tool-for-complex-data-discovery-now-on-github/

## 실습용 참고 자료

- OpenAI embeddings 예제로 query-document 유사도 계산 실습
- Elastic semantic search 튜토리얼로 문서 인덱싱과 검색 실습
- Neo4j GraphAcademy의 Cypher Fundamentals, Graph Data Modeling Fundamentals, Neo4j & GenerativeAI Fundamentals 과정 활용

## 추천 학습 포인트

- Chunking 기준이 retrieval 품질에 주는 영향을 실험할 것
- GraphRAG는 모든 질의에 적용하지 말고 관계 질의, 경로 질의, 멀티홉 질의 위주로 평가할 것
- Hybrid retrieval은 규칙 기반으로 시작하고 이후 성능 데이터를 보고 정교화할 것

## 최소 산출물과 연결

- Vector Index
- Graph 구축 파이프라인
- GraphRAG 질의 예제
- Retrieval 비교 평가표
