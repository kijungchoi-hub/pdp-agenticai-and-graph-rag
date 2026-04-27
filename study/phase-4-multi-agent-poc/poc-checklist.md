# PoC Checklist

Phase 4 End-to-End PoC의 완료 여부를 확인하기 위한 체크리스트다.

## 구현

- [x] Intent Analyzer가 질의를 `definition`, `comparison`, `dependency`, `path`, `synthesis`, `evidence` 중 하나로 분류한다.
- [x] Planner가 질의, intent, router 선택을 바탕으로 실행 단계를 생성한다.
- [x] Retrieval Router가 Vector, Graph, Hybrid 중 하나를 선택하고 이유를 남긴다.
- [x] Vector Retriever가 문서 chunk, score, source path를 반환한다.
- [x] Graph Retriever가 관계 path와 source path를 반환한다.
- [x] Hybrid Retriever가 Vector와 Graph 결과를 함께 반환한다.
- [x] Answer Generator가 citation을 포함한 답변 객체를 만든다.
- [x] 실행 trace에 latency, citation count, success 여부를 기록한다.
- [x] 외부 API 없이 실행 가능한 CLI entrypoint를 제공한다.

## 검증

- [x] 정의형 질의가 Vector Retriever로 라우팅된다.
- [x] 관계/의존성 질의가 Graph Retriever로 라우팅된다.
- [x] 근거와 종합을 요구하는 질의가 Hybrid Retriever로 라우팅된다.
- [x] 검색 결과가 없거나 약하면 한계를 답변에 포함한다.
- [x] citation이 없는 성공 답변을 허용하지 않는다.
- [x] 데모 시나리오 5건 기준 KPI를 기록한다.

## 데모 준비

- [x] `demo-scenarios.md`에 발표용 질의와 기대 흐름을 정리했다.
- [x] `kpi-report.md`에 목표값과 초기 측정값을 정리했다.
- [x] `retrieval-router-rules.md`에 분기 기준을 문서화했다.
- [x] `multi-agent-workflow.md`에 Agent별 입출력 계약을 기록했다.
- [x] CLI 실행 예시를 README에 연결한다.

## 후속 개선

- [ ] 실제 embedding 모델과 vector DB를 연결한다.
- [ ] `graph-data.json`에 canonical node schema를 추가한다.
- [ ] 평가 질의셋을 JSONL로 분리하고 자동 채점한다.
- [ ] LLM 기반 Answer Generator를 선택 옵션으로 추가한다.
- [ ] Router confidence와 fallback 횟수를 KPI에 포함한다.
