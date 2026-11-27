# Architecture Overview

## Design Philosophy

ScholarlyForge treats academic text improvement as a *long-horizon process* rather than a single generative call. The system is deliberately slow and iterative: multiple specialised passes, evaluation, and revision over hours.

## Components

### Orchestrator (`orchestrator.py`)
Owns the wall-clock session. It:
- Loads configuration and the initial draft
- Runs the Critic → Style → Voice cycle repeatedly
- Enforces minimum cycle intervals and total time budget
- Writes versioned artifacts after every cycle

### Model Client (`models.py`)
Thin wrapper around the local inference server (currently Ollama). Responsible for:
- Selecting the correct model per role
- Setting temperature and context length appropriately
- Handling long-running generation requests

### Prompts (`prompts.py`)
Role-specific system prompts that keep each model focused on a narrow responsibility. This separation is intentional: a single model asked to “make this more academic and more human” tends to produce generic results.

### State (`state.py`)
Simple file-based versioning. Every cycle produces:
- `NN_critique.md`
- `NN_draft.md`

The original is always preserved as `00_original.md`. The final polished text is written to `final.md` at session end.

### Metrics (`metrics.py`)
Currently minimal surface statistics. Phase 2 will introduce more meaningful signals (lexical diversity, transition markers, hedging patterns, self-consistency checks) to decide when further cycles yield diminishing returns.

## Planned Evolution

**Phase 2**
- True multi-model routing (different models or different quantizations per role)
- Basic quality plateau detection
- Section-aware chunking for longer documents

**Phase 3**
- Optional retrieval from a local paper corpus
- Richer configuration of disciplinary conventions
- Lightweight terminal or local web progress view
