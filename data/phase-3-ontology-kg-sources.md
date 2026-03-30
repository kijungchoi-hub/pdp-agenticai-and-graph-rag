# Phase 3 학습 소스

대상 문서: [phase-3-ontology-kg.md](../plan/phase-3-ontology-kg.md)

## 학습 목적

Knowledge Graph를 의미적으로 정교화하기 위해 Ontology, RDF/OWL, 엔터티 정규화와 매핑 규칙을 이해하기 위한 자료 모음입니다.

## 권장 학습 순서

1. Ontology, taxonomy, schema의 차이를 이해한다.
2. OWL 2와 RDF 기본 개념을 익힌다.
3. 현재 그래프 구조를 Ontology 기준으로 재정리한다.
4. 엔터티 매핑과 synonym normalization 규칙을 설계한다.

## 공식 문서

- OWL 2 Web Ontology Language Overview: https://www.w3.org/TR/owl-overview/
- RDF Primer: https://www.w3.org/TR/rdf-primer/
- Neo4j GraphAcademy Graph Data Modeling Fundamentals: https://graphacademy.neo4j.com/

## 핵심 개념 자료

- W3C SKOS Reference: https://www.w3.org/TR/skos-reference/
- RDF Schema 1.1: https://www.w3.org/TR/rdf-schema/
- OWL 2 Primer: https://www.w3.org/TR/owl2-primer/

## 실습용 참고 자료

- 현재 도메인 엔터티를 Class, Relation, Property로 분류하는 워크시트 작성
- alias, acronym, synonym 사례를 20건 이상 모아 canonical form 규칙 작성
- Neo4j 모델과 Ontology 문서를 분리해 관리

## 추천 학습 포인트

- Ontology는 retrieval과 reasoning을 돕는 수준으로 제한할 것
- 물리 저장 스키마와 의미 모델을 혼동하지 말 것
- 정규화 규칙은 예외보다 canonical naming rule을 우선 정의할 것

## 최소 산출물과 연결

- Ontology 정의서
- Graph Schema 개정본
- Entity Mapping Rule
- Synonym 정규화 정책
