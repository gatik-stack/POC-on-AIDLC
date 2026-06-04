# AI-DLC × Codex POC

Proof-of-concept setting up the AWS Labs **AI-DLC** workflow with **OpenAI Codex**
on a sample To-Do REST API.

## Contents

```
aidlc-codex-poc/
├── AI-DLC-Codex-POC-Report.md   # Full research + POC + findings report
├── setup-aidlc-codex.sh         # Installs AI-DLC rules for Codex (AGENTS.md)
└── todo-api/                     # Sample target project
    ├── app.py                    # Minimal runnable FastAPI To-Do API
    └── .aidlc-rule-details/      # (populated by the setup script)
```

## Quick start

```bash
# 1. Install AI-DLC rules into the sample project for Codex
chmod +x setup-aidlc-codex.sh
./setup-aidlc-codex.sh ./todo-api
# -> creates todo-api/AGENTS.md and todo-api/.aidlc-rule-details/

# 2. (optional) run the seed app
cd todo-api
pip install fastapi uvicorn
uvicorn app:app --reload

# 3. Open todo-api/ in Codex and start the workflow:
#    "Using AI-DLC, add input validation, pagination, and tests to this To-Do API."
```

## What to read first

Open **`AI-DLC-Codex-POC-Report.md`** — it contains the full architecture
research, execution-flow diagram, multi-agent support table, POC steps,
findings, challenges, and adoption recommendations.

## Why AGENTS.md?

Codex automatically discovers and loads `AGENTS.md` from the project root on
session start. AI-DLC's `core-workflow.md` is simply copied to `AGENTS.md`,
so no Codex-specific configuration is required — this is the entire integration.