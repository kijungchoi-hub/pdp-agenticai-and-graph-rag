# Phase 2 Practice

Minimal retrieval prototypes for Vector, Graph, and Hybrid retrieval.

## Run

From the repository root:

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py "Tool Calling과 Retriever는 어떻게 연결되는가?"
```

Modes:

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py --mode build-index --rebuild
python study\phase-2-rag-graphrag\practice\validate_graph_schema.py --pretty
python study\phase-2-rag-graphrag\practice\retrievers.py --mode vector "Agent와 일반 LLM 앱의 차이는?"
python study\phase-2-rag-graphrag\practice\retrievers.py --mode graph "Phase 4 PoC는 어떤 Retriever에 의존하는가?"
python study\phase-2-rag-graphrag\practice\retrievers.py --mode hybrid "GraphRAG PoC를 만들려면 무엇부터 해야 하는가?"
```

Embedding providers:

```powershell
python study\phase-2-rag-graphrag\practice\retrievers.py --mode build-index --rebuild --embedding-provider local
python study\phase-2-rag-graphrag\practice\retrievers.py --mode build-index --rebuild --embedding-provider sentence-transformers
python study\phase-2-rag-graphrag\practice\retrievers.py --mode build-index --rebuild --embedding-provider openai
```

`sentence-transformers` requires the package to be installed. `openai` uses the
OpenAI embeddings HTTP API directly and requires `OPENAI_API_KEY`. When neither
is configured, use the default `local` provider.

Provider comparison:

```powershell
python study\phase-2-rag-graphrag\practice\compare_embeddings.py --providers local sentence-transformers --rebuild --pretty
```

The comparison writes `study/phase-4-multi-agent-poc/reports/embedding-comparison.json`.

This prototype uses only the Python standard library. The Vector Retriever uses
a deterministic local hash embedding and stores chunk vectors in
`vector-index.sqlite`. It is not a production semantic embedding model, but it
validates the embedding, vector-store, metadata, and evaluation flow without
requiring API credentials or external services.

The Graph Retriever loads edges from [graph-data.json](./graph-data.json), so
graph relationships can be updated without changing Python code. The graph data
uses canonical node IDs, aliases, confidence, and source paths while retaining
legacy `source` and `target` names for readable path output.
