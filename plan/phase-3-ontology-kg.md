# Phase 3. Ontology + Knowledge Graph

기간: 5~6주

학습 소스: [phase-3-ontology-kg-sources.md](../data/phase-3-ontology-kg-sources.md)

## 1. Phase 목표

이 Phase의 목적은 GraphRAG에서 사용한 엔터티/관계 구조를 임시 그래프 수준에서 끝내지 않고, 일관된 의미 체계를 가진 Ontology와 Knowledge Graph로 정교화하는 것입니다.

학습 완료 시점에는 다음을 수행할 수 있어야 합니다.

- 도메인 개념을 Class, Relation, Property로 구조화할 수 있다.
- 엔터티를 Ontology 클래스에 매핑할 수 있다.
- 동의어, 약어, 중복 엔터티를 정규화할 수 있다.
- Graph Schema와 Ontology의 관계를 설명할 수 있다.

## 2. 핵심 학습 질문

- 단순 그래프와 Ontology 기반 그래프의 차이는 무엇인가?
- Class와 instance를 언제 구분해야 하는가?
- 온톨로지 과설계를 피하려면 어디까지 정의해야 하는가?
- GraphRAG 품질 향상에 Ontology가 실제로 어떤 기여를 하는가?

## 3. 세부 학습 범위

### Ontology 기본

- Ontology 개념
- Class, Subclass, Relation, Property
- Domain/Range
- Controlled Vocabulary
- Taxonomy와 Ontology의 차이

### Knowledge Graph 정교화

- Entity normalization
- Alias/Synonym 처리
- Canonical ID 부여
- Schema validation
- Inference 가능한 관계 정의

### 표준과 모델링

- OWL 2 기본 개념
- RDF/Property Graph 차이 이해
- 실무형 경량 온톨로지 설계 방식

## 4. 주차별 상세 계획

### 5주차: Ontology 초안 설계

학습 목표

- 도메인 핵심 개념과 관계를 구조화한다.
- 과도한 모델링 없이 최소 유효 온톨로지 초안을 만든다.

학습 항목

- 주요 개체군 도출
- 클래스 계층 정의
- 핵심 관계와 속성 정의
- 용어 사전과 명명 규칙 수립

실습 과제

- 도메인에서 자주 등장하는 명사/관계를 수집
- Person, Organization, Product, Document 같은 상위 클래스 설계
- works_for, owns, depends_on, refers_to 같은 관계 정의

완료 기준

- Ontology 초안 문서 작성
- 클래스/관계/속성 목록 정리
- 명명 규칙과 용어집 작성

### 6주차: 엔터티 매핑과 정규화 규칙 수립

학습 목표

- 추출된 엔터티를 Ontology 클래스에 매핑한다.
- 중복/동의어 문제를 줄이는 정규화 규칙을 만든다.

학습 항목

- Entity to Ontology mapping
- Alias, Synonym, Abbreviation 정규화
- 그래프 검증 규칙
- 추론 가능한 관계 정의 여부 검토

실습 과제

- 기존 GraphRAG 추출 결과를 Ontology 기준으로 재정렬
- 동일 엔터티 후보 병합 규칙 정의
- 누락/충돌 사례를 찾아 수동 검토

완료 기준

- Entity Mapping Rule 문서 작성
- Graph Schema 개정본 작성
- 대표적인 충돌 사례와 해결 방식 기록

## 5. 예시 모델

```text
Class: Person, Organization, Product, Document, System, Incident
Relation: works_for, owns, uses, refers_to, depends_on, causes, mentioned_in
Property: name, alias, created_at, status, source_id
```

## 6. 권장 설계 원칙

- 처음부터 완전한 Ontology를 만들려 하지 말 것
- Retrieval과 reasoning에 필요한 개념만 우선 정의할 것
- 사람마다 다르게 쓰는 용어를 canonical form으로 정리할 것
- 문서 소스 기준 추적 가능성을 유지할 것
- 그래프 저장 구조와 의미 모델을 혼동하지 말 것

## 7. 산출물

- Ontology 정의서
- 도메인 용어집
- Entity Mapping Rule
- Alias/Synonym 정규화 규칙
- Graph Schema 개정본
- 엔터티 충돌 사례집

## 8. 점검 체크리스트

- Class, Relation, Property를 구분해서 정의했는가
- 온톨로지에 없는 엔터티 처리 방식을 정했는가
- 동의어 및 약어 정규화 규칙이 있는가
- Graph Schema와 Ontology 간 매핑이 문서화되었는가
- Retrieval 품질 향상에 기여하는 구조인지 검토했는가

## 9. 예상 리스크와 대응

- Ontology 정의 범위가 지나치게 커짐
- 대응: Retrieval/QA에 필요한 클래스만 우선 채택

- 엔터티 매핑 규칙이 애매해 일관성이 떨어짐
- 대응: 예외 규칙보다 canonical rule을 먼저 정의

- 그래프 저장소 구조와 의미 모델이 뒤섞임
- 대응: 논리 모델과 물리 저장 모델 문서를 분리

## 10. Phase 종료 산출 리뷰

종료 시점에 아래 질문에 답할 수 있어야 합니다.

- 현재 Ontology가 어떤 질의 품질 문제를 해결하는가?
- Entity normalization 규칙이 없을 때 어떤 오류가 발생하는가?
- 다음 Phase에서 Planner와 Retrieval Router가 이 Ontology를 어떻게 활용할 수 있는가?
