# 📄 REACT : SYNERGIZING REASONING AND ACTING IN LANGUAGE MODELS

- 👤 작성자: Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao
- 📅 발행일: 미상
- 📄 페이지 수: p. 33


## 개요

본 연구는 언어 모델(LLM)의 추론(reasoning)과 행동(acting) 능력을 통합하는 ReAct라는 새로운 프롬프트 기반 패러다임을 제안함.

ReAct는 LLM이 추론 과정과 행동을 상호 교환적으로 생성하도록 하여, 추론은 행동 계획 수립 및 예외 처리에 도움을 주고, 행동은 외부 정보 획득을 가능하게 함.

HotpotQA, Fever, ALFWorld, WebShop과 같은 다양한 벤치마크에서 ReAct는 기존 최신 기술 대비 우수한 성능을 보였으며, 인간의 해석 가능성과 신뢰성을 향상시킴.

특히, HotpotQA와 Fever에서는 Wikipedia API와의 상호작용을 통해 환각 및 오류 전파 문제를 극복했으며, ALFWorld와 WebShop에서는 적은 수의 예시만으로도 기존 강화 학습 및 모방 학습 방법론을 뛰어넘는 성공률을 기록함.

ReAct는 의사 결정 및 추론 과정에 대한 인간의 해석을 용이하게 하며, 인간이 에이전트의 행동을 제어하거나 수정할 수 있는 가능성을 제시함.


## 주요 내용

### 1. 서론

인간 지능의 특징은 작업 지향적 행동과 내적 언어 추론의 통합이며, 이는 자기 조절 및 전략 수립에 중요함

ReAct는 LLM이 추론과 행동을 상호 보완적으로 활용하여 언어 이해 및 의사 결정 작업을 수행하는 방법을 제안함

기존 연구는 추론이나 행동을 개별적으로 다루었으나, ReAct는 이를 통합하여 시너지 효과를 창출함

ReAct는 HotpotQA, Fever, ALFWorld, WebShop 등 다양한 벤치마크에서 기존 방법론 대비 우수한 성능을 보임

ReAct는 모델의 해석 가능성과 신뢰성을 향상시켜 인간과의 협업 가능성을 제시함


### 2. ReAct: 추론과 행동의 시너지

ReAct는 에이전트의 행동 공간을 언어 공간으로 확장하여 추론(thought)을 추가함

추론은 외부 환경에 직접적인 영향을 미치지 않지만, 현재 컨텍스트를 기반으로 정보를 구성하고 다음 추론이나 행동을 지원하는 데 사용됨

ReAct는 Few-shot 학습 설정을 통해 동결된 대규모 언어 모델(LLM)을 사용하여 추론과 행동을 생성함

다단계 추론이 필요한 작업에서는 추론과 행동을 번갈아 수행하며, 의사 결정 작업에서는 추론이 간헐적으로 발생할 수 있음


### 3. 지식 집약적 추론 작업

HotpotQA와 Fever 데이터셋을 사용하여 ReAct의 성능을 평가함

Wikipedia API와의 상호작용을 통해 ReAct는 추론을 지원하는 정보를 검색하고, 추론을 통해 검색 대상을 목표화함

ReAct는 표준 프롬프팅, CoT, Act-Only 등 기존 방법론 대비 우수한 성능을 보임

CoT-SC (Self-Consistency)와 ReAct를 결합한 방식이 HotpotQA와 Fever에서 최고의 성능을 기록함

ReAct는 환각(hallucination) 문제를 감소시키고, 추론 과정을 더 신뢰할 수 있게 만듦

검색 결과의 정보성을 ReAct의 성공에 중요한 요소로 나타남


### 4. 의사 결정 작업

ALFWorld와 WebShop과 같은 언어 기반 상호작용 의사 결정 작업에서 ReAct의 효과를 검증함

ReAct는 ALFWorld에서 Act보다 높은 성공률을 보였으며, BUTLER와 같은 기존 방법론도 능가함

WebShop에서는 ReAct가 기존 방법론 대비 10%의 성공률 향상을 기록하며, 지시 사항에 맞는 제품을 더 잘 식별함

ReAct는 내부 추론과 외부 피드백의 조합을 통해 성능을 향상시킴


### 5. 관련 작업

추론을 위한 언어 모델 연구로 Chain-of-Thought (CoT)가 있으며, ReAct는 CoT를 넘어 행동과의 통합을 시도함

의사 결정을 위한 언어 모델 연구에서 WebGPT, SimpleTOD 등이 있으나, ReAct는 추론 절차를 명시적으로 모델링함

로봇 공학 및 대화 시스템에서도 LLM이 활용되지만, ReAct는 더 저렴한 방식으로 정책 학습이 가능함


### 6. 결론

ReAct는 LLM에서 추론과 행동을 시너지화하는 효과적인 방법론임

다양한 실험을 통해 ReAct가 해석 가능한 의사 결정 추적을 제공하며 우수한 성능을 달성함을 보임

In-context 학습의 한계를 극복하기 위해 Fine-tuning 접근법도 탐색함

향후 연구에서는 더 많은 인간 주석 데이터와 강화 학습 등과의 결합을 통해 ReAct의 잠재력을 확장할 수 있음
