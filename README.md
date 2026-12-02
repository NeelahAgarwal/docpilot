# DocPilot

An AI assistant that answers questions about your documents and shows where it found each answer.

🚧 Work in progress: I'm building it step by step while learning production AI engineering.

## Run it

```bash
uv sync
uv run uvicorn docpilot.main:app --reload
```

Then open http://localhost:8000/docs

## Test it

```bash
uv run pytest
```
