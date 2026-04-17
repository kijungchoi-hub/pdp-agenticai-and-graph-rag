# Prototype Notes

Phase 1 단일 Agent 프로토타입 실행 기록입니다.

## 구현 범위

- LangGraph `StateGraph` 기반 단일 Agent 제어 루프 구현
- `add`, `multiply`, `divide` 산술 도구 정의
- LLM이 도구 호출 여부를 결정하고, 도구 실행 결과를 다시 메시지 상태에 반영
- `SHOW_AGENT_GRAPH=1`일 때만 Mermaid 렌더링을 시도하도록 구성
- 모델 선택은 `ANTHROPIC_API_KEY`가 있으면 Anthropic, 없으면 `OPENAI_API_KEY` 기반 OpenAI 모델 사용

## 입력 예시

```text
Add 3 and 4.
```

## 실행 결과

실행 명령:

```powershell
cd study\phase-1-agentic-ai\practice
$env:PYTHONPATH='src'
..\..\..\.venv\Scripts\python.exe -m practice.main
```

로컬 검증 명령:

```powershell
cd study\phase-1-agentic-ai\practice
$env:PYTHONPATH='src'
..\..\..\.venv\Scripts\python.exe -m practice.main --local --samples
```

확인된 결과:

- `practice.main` import, LangGraph 구성, 도구 바인딩 단계는 통과했다.
- `LOCAL_AGENT_TEST=1` 모드에서 LangGraph 제어 루프가 정상 실행되었다.
- 로컬 검증 출력은 `HumanMessage -> AIMessage(tool_call=add) -> ToolMessage(7) -> AIMessage(final answer)` 순서로 확인되었다.
- 첫 실행은 샌드박스 네트워크 권한 문제로 OpenAI API 접속에 실패했다.
- 권한 상승 후 재실행에서는 API 접속 단계까지 진행했지만, 로컬 Python 환경의 SSL 인증서 검증 실패로 중단되었다.
- `truststore`를 추가해 Windows 신뢰 저장소를 Python TLS 검증에 연결한 뒤 SSL 오류는 해결되었다.
- 실제 LLM API 호출은 OpenAI 서버까지 도달했으나, 현재 환경의 API 키가 유효하지 않아 401 인증 오류로 중단되었다.
- 외부 API 없이 제어 루프를 검증할 수 있도록 `LOCAL_AGENT_TEST=1` 모드를 추가했다.
- CLI 입력을 지원하도록 바꿨다. 단일 질의는 `python -m practice.main "Add 3 and 4."`, 로컬 샘플은 `python -m practice.main --local --samples`로 실행한다.
- Phase 2 Retriever를 LangChain tool로 연결했다: `vector_search`, `graph_search`, `hybrid_search`.
- 로컬 모드에서 Vector/Graph/Hybrid 검색 질의가 각각 Phase 2 Retriever를 호출하는 것을 확인했다.
- 따라서 현재 검증 상태는 "로컬 tool-calling 루프 검증 완료, SSL 해결 완료, 실제 LLM 호출은 유효한 API 키 설정 후 재검증 필요"다.

실패 지점:

```text
openai.AuthenticationError: Error code: 401
Incorrect API key provided.
```

예상 정상 흐름:

1. HumanMessage에 사용자 요청이 들어간다.
2. LLM이 `add` 도구 호출을 생성한다.
3. `tool_node`가 `add(a=3, b=4)`를 실행한다.
4. ToolMessage에 `7`이 기록된다.
5. LLM이 최종 답변을 생성한다.

## 개선 포인트

- 표준 입력 또는 파일 기반 batch 입력을 추가한다.
- `llm_calls`, 선택 도구, 도구 인자, 실행 결과를 구조화 로그로 출력한다.
- `divide(a, b)`에서 `b == 0`일 때 실패 메시지를 반환하는 fallback은 확인했다. 다음 단계에서는 LLM이 이 실패 관찰을 보고 대체 답변을 만들도록 프롬프트를 개선한다.
- Phase 2 Retriever tool 결과를 원문 JSON 그대로 반환하지 않고 요약 응답으로 합성하도록 로컬 응답 포맷을 개선한다.
- 실제 LLM 검증을 위해 유효한 `OPENAI_API_KEY` 또는 `ANTHROPIC_API_KEY`를 다시 설정한다.
