# Phase 4 PoC Evaluation Report

- Dataset: `C:\Workspace\Development\workspace_for_ai\PDP\pdp-agentic-ai-and-graph-rag\study\phase-4-multi-agent-poc\practice\eval-queries.jsonl`
- Total cases: 5
- Router accuracy: 100.0%
- Retrieval accuracy: 100.0%
- Success match rate: 100.0%
- Citation coverage: 100.0%
- End-to-end success rate: 100.0%
- Average latency: 10.43ms

## Cases

| ID | Router | Source Hit | Success | Latency | Citations | Failure |
| --- | --- | --- | --- | ---: | ---: | --- |
| q1_definition | vector | True | True | 17.71 | 3 | None |
| q2_dependency | graph | True | True | 1.17 | 9 | None |
| q3_synthesis | hybrid | True | True | 16.38 | 12 | None |
| q4_comparison | vector | True | True | 14.7 | 3 | None |
| q5_missing | graph | True | False | 2.2 | 10 | missing_evidence |
