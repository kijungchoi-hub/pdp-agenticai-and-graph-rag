# Phase 2 Practice

Minimal retrieval prototypes for Vector, Graph, and Hybrid retrieval.

## Run

From the repository root:

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py "Tool Calling과 Retriever는 어떻게 연결되는가?"
```

Modes:

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py --mode vector "Agent와 일반 LLM 앱의 차이는?"
python study\phase-2-rag-graphrag\practice\retrievers.py --mode graph "Phase 4 PoC는 어떤 Retriever에 의존하는가?"
python study\phase-2-rag-graphrag\practice\retrievers.py --mode hybrid "GraphRAG PoC를 만들려면 무엇부터 해야 하는가?"
```

This prototype uses only the Python standard library. The Vector Retriever uses
a deterministic local hash embedding index. It is not a production semantic
embedding model, but it validates the embedding-index interface, metadata, and
evaluation flow without requiring API credentials.

The Graph Retriever loads edges from [graph-data.json](./graph-data.json), so
graph relationships can be updated without changing Python code.
