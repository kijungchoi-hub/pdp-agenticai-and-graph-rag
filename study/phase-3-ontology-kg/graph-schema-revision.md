# Graph Schema Revision

Phase 2의 그래프 스키마는 GraphRAG 실험을 위한 최소 edge 목록이었다. Phase 3에서는 Ontology와 Entity Mapping 규칙을 반영해 중복 엔터티를 줄이고, Router와 KPI 평가가 같은 그래프를 사용할 수 있도록 스키마를 개정한다.

## 변경 전 스키마

Phase 2 practice의 `graph-data.json`은 다음 형태의 edge만 가진다.

```json
{
  "source": "Tool Calling",
  "relation": "EXTENDS_TO",
  "target": "Vector Retriever",
  "source_path": "study/phase-2-rag-graphrag/vector-index-plan.md"
}
```

장점은 구현이 단순하다는 점이다. 단점은 노드 class, canonical ID, alias, confidence가 없어 `Router`와 `Retrieval Router` 같은 표현을 안정적으로 병합하기 어렵다는 점이다.

## 변경 후 논리 스키마

### Node

| 필드 | 필수 | 설명 |
| --- | --- | --- |
| `canonical_id` | 예 | 안정적 ID |
| `name` | 예 | canonical 표시명 |
| `class` | 예 | `Phase`, `Concept`, `Artifact`, `Component`, `Retriever`, `KPI`, `FailureCase` |
| `aliases` | 아니오 | 동의어와 약어 |
| `description` | 아니오 | 한 문장 설명 |
| `source_path` | 예 | 주요 근거 문서 |
| `phase` | 아니오 | 관련 Phase |
| `status` | 아니오 | `planned`, `implemented`, `validated`, `backlog` |

### Edge

| 필드 | 필수 | 설명 |
| --- | --- | --- |
| `source_id` | 예 | source node canonical ID |
| `relation` | 예 | 온톨로지에 정의된 관계 |
| `target_id` | 예 | target node canonical ID |
| `source_path` | 예 | 관계 근거 문서 |
| `confidence` | 아니오 | 수동 정의는 `1.0`, 자동 추출은 모델 점수 |
| `evidence_text` | 아니오 | 관계를 뒷받침하는 짧은 원문 요약 |

## 수정 사항

| 항목 | 변경 전 | 변경 후 |
| --- | --- | --- |
| 노드 식별 | 문자열 이름 | `canonical_id` 기반 |
| 노드 유형 | 없음 | Ontology class 필수 |
| 동의어 처리 | 검색 시 임시 token matching | `aliases`와 용어집 기반 정규화 |
| 관계 유형 | 자유 문자열 | 허용 relation 목록으로 제한 |
| 근거 추적 | edge 단위 `source_path` | node와 edge 모두 `source_path` |
| 신뢰도 | 없음 | `confidence` 추가 |
| 평가 연결 | 문서에만 존재 | `KPI`, `FailureCase` 노드와 연결 |

## 수정 이유

- GraphRAG 질의는 이름 매칭보다 엔터티 정규화 품질에 크게 좌우된다.
- Multi-Agent PoC에서는 Router가 선택한 검색 전략과 실패 원인을 같은 구조로 추적해야 한다.
- Citation을 문서 chunk뿐 아니라 그래프 edge에도 연결해야 설명 가능한 답변을 만들 수 있다.
- KPI 리포트가 검색 결과와 분리되어 있으면 개선 대상을 역추적하기 어렵다.

## 적용 계획

1. 기존 `graph-data.json` edge를 유지해 현재 practice 코드는 깨지지 않게 둔다.
2. 다음 확장에서 `nodes` 배열을 추가하고 edge는 `source_id`, `target_id`를 병행 저장한다.
3. `retrievers.py`는 이름 기반 edge를 읽되, `canonical_id`가 있으면 우선 사용하도록 확장한다.
4. confidence가 낮은 edge는 답변 본문 근거가 아니라 "추가 후보"로만 노출한다.

## 영향 범위

- Phase 2 `Graph Retriever`: seed 선택과 경로 출력이 canonical ID 기반으로 안정화된다.
- Phase 3 `Entity Mapping`: alias 충돌 검토와 수동 승인 흐름이 필요해진다.
- Phase 4 `Retrieval Router`: `QuestionType -> Retriever` 선택 근거를 그래프로 설명할 수 있다.
- Phase 4 `KPI Report`: 실패 케이스를 구성 요소와 연결해 개선 backlog로 전환할 수 있다.
