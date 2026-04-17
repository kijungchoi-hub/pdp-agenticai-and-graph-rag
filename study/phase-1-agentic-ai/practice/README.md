# Practice

Phase 1 agentic AI study notes with a minimal runnable Python package.

## Run

From this directory:

```powershell
$env:PYTHONPATH='src'
python -m practice.main "Add 3 and 4."
```

If you use a virtual environment, activate `.venv` first.

The project uses `truststore` so Python can use the operating system trust
store for HTTPS certificate verification on Windows.

## Local Test

Use this mode to verify the LangGraph control loop without calling an external
LLM API:

```powershell
$env:PYTHONPATH='src'
python -m practice.main --local --samples
```

Run one local query:

```powershell
$env:PYTHONPATH='src'
python -m practice.main --local "Divide 8 by 0."
```
