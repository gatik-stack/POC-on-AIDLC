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


## What to read first

Open **`AI-DLC-Codex-POC-Report.md`** — it contains the full architecture
research, execution-flow diagram, multi-agent support table, POC steps,
findings, challenges, and adoption recommendations.
