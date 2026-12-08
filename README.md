# Kronos Model Serving · Portfolio Edition

Clean implementation of the original service boundary: validate a request, select a bounded synthetic history, run an injectable backend, and report typed results.

## Architecture

```mermaid
flowchart LR
  A[CLI or MCP adapter] --> B[Validated request]
  B --> C[Synthetic series cache]
  C --> D[Mock inference backend]
  D --> E[Score or composite result]
```

## Run locally

Python 3.10 or newer. From this directory:

```sh
python demo.py status
python demo.py forecast --resolution medium --as-of 100
python demo.py composite --as-of 100
```

## Tests

```sh
python -m unittest -v
```

## Scope

This is not a drop-in replacement. No model weights, vendor code, private scoring rules, actual market data or original dashboard. Scores are illustrative, not predictions. Optional MCP: install the official Python `mcp` package and run `python mcp_entry.py` from an MCP host over stdio.
