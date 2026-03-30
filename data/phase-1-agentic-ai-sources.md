# Phase 1 학습 소스

대상 문서: [phase-1-agentic-ai.md](../plan/phase-1-agentic-ai.md)

## 학습 목적

Agentic AI의 기본 구조, Planner/Executor 패턴, 상태 기반 오케스트레이션의 필요성을 이해하고 최소 Agent 프로토타입을 구현하기 위한 자료 모음입니다.

## 권장 학습 순서

1. Agent 오케스트레이션 개념을 이해한다.
2. Agent 패턴 관련 대표 논문을 읽는다.
3. LangGraph 또는 CrewAI 중 한 가지 프레임워크를 선택해 빠르게 실습한다.

## 공식 문서

- LangGraph Overview: https://docs.langchain.com/oss/python/langgraph/overview
- LangGraph Python Docs: https://docs.langchain.com/oss/python/langgraph
- CrewAI Documentation: https://docs.crewai.com/

## 핵심 논문 및 개념 자료

- ReAct: Synergizing Reasoning and Acting in Language Models: https://arxiv.org/abs/2210.03629
- Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models: https://arxiv.org/abs/2305.04091
- Tree of Thoughts: Deliberate Problem Solving with Large Language Models: https://arxiv.org/abs/2305.10601

## 실습용 참고 자료

- LangGraph Quickstart와 state graph 예제를 먼저 따라 하며 state, node, edge 개념을 확인
- CrewAI Quickstart로 agent, task, flow 개념을 비교
- 단일 Agent CLI를 구현하면서 planner prompt와 executor prompt를 분리

## 추천 학습 포인트

- Agent와 workflow를 같은 것으로 보지 말 것
- 상태 저장이 필요한 이유를 코드 관점에서 이해할 것
- Tool calling 실패 시 fallback을 어떻게 처리할지 설계할 것

## 최소 산출물과 연결

- Agent 구조 다이어그램
- Planner/Executor 책임 분리표
- Task decomposition 예제
- 단일 Agent 프로토타입 코드
