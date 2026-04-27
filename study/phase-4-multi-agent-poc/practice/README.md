# Phase 4 Practice

This directory contains a local CLI PoC that wires together the Phase 4 multi-agent workflow with the Phase 2 retrieval prototype.

## Run

From the repository root:

```powershell
python study\phase-4-multi-agent-poc\practice\poc_cli.py --pretty "Phase 4 PoC는 어떤 Retriever에 의존하는가?"
```

More examples:

```powershell
python study\phase-4-multi-agent-poc\practice\poc_cli.py --pretty "Agent와 일반 LLM 앱의 차이는 무엇인가?"
python study\phase-4-multi-agent-poc\practice\poc_cli.py --pretty "GraphRAG 기반 PoC를 만들려면 무엇부터 해야 하는지 근거와 함께 설명해줘."
python study\phase-4-multi-agent-poc\practice\poc_cli.py --pretty "없는 시스템 X와 Phase 9의 연결을 알려줘."
```

The CLI uses only the Python standard library and the existing Phase 2 `retrievers.py`, so it does not require API keys.

## Evaluate

```powershell
python study\phase-4-multi-agent-poc\practice\evaluate_poc.py --pretty
```

The evaluation dataset lives in [eval-queries.jsonl](./eval-queries.jsonl). Each row defines the query, expected router, expected evidence sources, and expected success flag.
By default the evaluator writes JSON, CSV, and Markdown reports to
`study/phase-4-multi-agent-poc/reports`. Use `--no-save` for print-only mode.

## One-command verification

From the repository root:

```powershell
python scripts\verify_poc.py --pretty
```

Or with PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\verify_poc.ps1
```
