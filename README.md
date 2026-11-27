# ScholarlyForge

**Local multi-model autonomous text refinement system for long-horizon academic writing.**

ScholarlyForge accepts a draft term paper, essay, or research text and then works on it continuously for several hours (configurable, typically 4–8 hours) without further user intervention. It employs a staged pipeline of local models that iteratively improve structure, argumentation, academic register, clarity, and human-like flow.

All processing runs locally by default (Ollama / llama.cpp). No data leaves the machine unless you explicitly enable optional features.

## Design Goals

- **Long-horizon autonomy**: Set objectives once, then leave the system running for 5–6 hours.
- **Multi-model pipeline**: Specialized roles (Critic → Style Editor → Voice Refiner) rather than one-shot rewriting.
- **Transparency**: Every cycle produces versioned drafts, critiques, and rationales.
- **Privacy-first**: Fully local inference and storage.
- **Measurable progress**: Simple quality signals guide whether further cycles are warranted.

## High-Level Architecture

```
Draft Input
    ↓
[Orchestrator]
    ↓
┌─────────────────┐
│ 1. Structural & │  → Critique + Revision Plan
│    Argument Critic │
└─────────────────┘
    ↓
┌─────────────────┐
│ 2. Academic     │  → Formal register, precision, transitions
│    Style Editor │
└─────────────────┘
    ↓
┌─────────────────┐
│ 3. Human Voice  │  → Natural cadence, authorial voice, anti-AI patterns
│    & Clarity    │
└─────────────────┘
    ↓
Quality signals + versioning → next cycle or final output
```

## Quick Start (Phase 1)

```bash
# Prerequisites
# - Python 3.11+
# - Ollama running locally with at least one capable model (e.g. qwen2.5:14b or llama3.1:8b)

git clone https://github.com/Mohamadx2/ScholarlyForge.git
cd ScholarlyForge
pip install -r requirements.txt

# Copy and edit config
cp config.example.yaml config.yaml

# Run a long refinement session
python -m scholarlyforge run --input path/to/draft.md --hours 5
```

## Project Status

**Phase 1 (current)**: Single-model multi-step loop with file-based state and basic scheduling.

**Phase 2 (planned)**: Full three-role multi-model pipeline + quality metrics.

**Phase 3 (planned)**: Robust chunking for long documents, richer configuration, optional progress UI.

## Repository Structure

```
ScholarlyForge/
├── README.md
├── requirements.txt
├── config.example.yaml
├── scholarlyforge/
│   ├── __init__.py
│   ├── __main__.py
│   ├── orchestrator.py      # Main long-running loop
│   ├── models.py            # Local model interfaces (Ollama)
│   ├── prompts.py           # Role-specific system prompts
│   ├── state.py             # Versioning & cycle state
│   └── metrics.py           # Simple quality signals
├── examples/
│   └── sample_draft.md
└── docs/
    └── architecture.md
```

## License

MIT

---

Built for researchers and students who prefer local tools and sustained, goal-directed refinement over single-pass rewriting.
