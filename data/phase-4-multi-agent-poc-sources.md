# Phase 4 학습 소스

대상 문서: [phase-4-multi-agent-poc.md](../plan/phase-4-multi-agent-poc.md)

## 학습 목적

Planner, Router, Retriever, Answer Generator를 하나의 실행 가능한 Multi-Agent 시스템으로 통합하고, PoC 수준에서 평가 가능한 구조를 만드는 데 필요한 자료 모음입니다.

## 권장 학습 순서

1. LangGraph나 CrewAI 중 선택한 프레임워크의 orchestration 기능을 다시 본다.
2. Multi-Agent 역할 분리 기준과 상태 흐름을 설계한다.
3. Retrieval Router를 구현하고 Vector/Graph/Hybrid 분기 규칙을 검증한다.
4. End-to-End PoC를 만들고 KPI를 측정한다.

## 공식 문서

- LangGraph Overview: https://docs.langchain.com/oss/python/langgraph/overview
- LangGraph Python Docs: https://docs.langchain.com/oss/python/langgraph
- CrewAI Flows Documentation: https://docs.crewai.com/
- Neo4j GraphAcademy Generative AI 코스 모음: https://graphacademy.neo4j.com/

## 핵심 논문 및 개념 자료

- ReAct: Synergizing Reasoning and Acting in Language Models: https://arxiv.org/abs/2210.03629
- From Local to Global: A Graph RAG Approach to Query-Focused Summarization: https://arxiv.org/abs/2404.16130
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks: https://arxiv.org/abs/2005.11401

## 실습용 참고 자료

- LangGraph state graph 기반으로 Intent Analyzer -> Planner -> Router -> Retriever -> Answer Generator 흐름 구성
- GraphAcademy의 GraphRAG 및 Neo4j-backed chatbot 계열 과정을 참고해 PoC 범위를 축소
- 질의셋과 정답셋을 먼저 만든 뒤 PoC 평가 자동화 스크립트 작성

## 추천 학습 포인트

- Agent 수를 늘리기보다 역할 계약을 명확히 하는 데 집중할 것
- Planner와 Router의 책임을 분리할 것
- 증거와 출처를 응답에 항상 포함할 것
- KPI는 정확도와 응답 시간만이 아니라 citation 포함률까지 볼 것

## 최소 산출물과 연결

- Multi-Agent workflow
- Retrieval Router 규칙 문서
- End-to-End PoC
- KPI 측정 리포트
