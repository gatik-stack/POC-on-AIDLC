# AI-DLC × OpenAI Codex — Research & POC Report

**Author:** Ashish
**Repository under study:** https://github.com/awslabs/aidlc-workflows
**Goal:** Research the AWS Labs AI-DLC workflow architecture and run a small proof-of-concept using OpenAI Codex integration.

---

## 1. Executive Summary

AI-DLC (AI-Driven Development Life Cycle) is **not a tool or a library** — it is a *methodology* shipped as a set of Markdown "steering rules" that an AI coding agent reads and obeys. You drop one rules file into the location your agent watches, and the agent then runs software development as a disciplined, gated, auditable process instead of freestyle code generation.

The key insight: **the same `core-workflow.md` file powers every agent** — Codex, Claude Code, Cursor, GitHub Copilot, Amazon Q. The only difference between integrations is *where the file is placed* and *what it is named*. For Codex, the convention is `AGENTS.md` at the project root, which Codex auto-discovers on session start.

This POC sets up AI-DLC for Codex on a sample "To-Do REST API" project and documents the full execution flow.

---

## 2. Architecture Overview

### 2.1 What ships in the repo

```
aidlc-rules/
├── aws-aidlc-rules/
│   └── core-workflow.md          # The single entry-point ruleset
└── aws-aidlc-rule-details/
    ├── common/                   # Shared rules (welcome, content validation, state)
    ├── inception/                # WHAT-to-build stage rules
    ├── construction/             # HOW-to-build stage rules
    ├── operations/               # Deploy/monitor (placeholder, future)
    └── extensions/               # Opt-in rules (security, testing)
```

`core-workflow.md` is the brain. It conditionally references the detailed files in `.aidlc-rule-details/` only when a given stage needs them — this keeps the always-loaded context small.

### 2.2 Design tenets (from the repo)

- **No duplication** — one source of truth; tool-specific files are generated from it.
- **Methodology first** — nothing to install; it's rules, not software.
- **Reproducible** — rules are explicit enough that different models behave similarly.
- **Agnostic** — works with any IDE / agent / model.
- **Human in the loop** — the agent proposes, the human approves at every gate.

---

## 3. Execution Flow

```
User: "Using AI-DLC, build <X>"
        │
        ▼
[Workspace detection] ──► [Requirements gathering via question files]
        │
        ▼
   Show EXECUTION PLAN  ◄── user reviews which stages run / are skipped
        │
        ▼
┌──────────────────────────────────────────────┐
│  INCEPTION  → produce requirements, stories,  │
│               design, units of work           │
│      (GATE: user approves before proceeding)  │
├──────────────────────────────────────────────┤
│  CONSTRUCTION → component design, code, tests │
│      (GATE: user approves each stage)         │
├──────────────────────────────────────────────┤
│  OPERATIONS → deploy/monitor (placeholder)    │
└──────────────────────────────────────────────┘
        │
        ▼
 Artifacts written to  aidlc-docs/
 Progress tracked in   aidlc-docs/aidlc-state.md
 Every input logged in audit.md (raw, timestamped)
```

**Gates** are the heart of the model. At each natural decision point the agent stops and hands control back: a question file to answer, a document to approve, or a plan to review. Nothing proceeds without explicit human sign-off.

---

## 4. The Three Phases

| Phase | Question it answers | Activities | Status |
|---|---|---|---|
| 🔵 **Inception** | WHAT & WHY | Requirements analysis, user stories, application design, decomposition into parallel units of work, risk/complexity assessment | Active |
| 🟢 **Construction** | HOW | Detailed component design, code generation, build config, testing strategy, QA/validation | Active |
| 🟡 **Operations** | DEPLOY & RUN | Deployment automation, monitoring, production-readiness | Placeholder for future — all build/test currently lives in Construction |

**Adaptive execution:** simple requests skip stages that add no value; complex/risky changes get the full treatment. The agent always *shows the plan first* so you can add or exclude stages.

---

## 5. Governance & Quality Controls

- **Complete audit trail** — every user input and AI response logged in `audit.md` with timestamps. Inputs captured as *complete raw input*, never summarized or paraphrased.
- **Mandatory progress tracking** — the moment any plan step is completed, its checkbox is marked `[x]` in the *same* interaction. Stage-level progress tracked in `aidlc-state.md`.
- **Content validation** — content is validated against rules before any file is created.
- **No emergent behavior** — construction stages must use standardized 2-option completion messages; the agent is explicitly forbidden from inventing 3-option menus or new navigation patterns. This keeps behavior reproducible across models.

---

## 6. Multi-Agent Support — How Each Integration Works

Same `core-workflow.md`, different drop location:

| Agent | File / location | Discovery |
|---|---|---|
| **OpenAI Codex** | `./AGENTS.md` | Auto-loaded from project root on session start |
| **Claude Code** | `./CLAUDE.md` (or `.claude/CLAUDE.md`) | Project memory file |
| **Cursor** | `.cursor/rules/ai-dlc-workflow.mdc` | Project Rules (with frontmatter `alwaysApply: true`) |
| **GitHub Copilot** | `.github/copilot-instructions.md` | Auto-applied to all chat in workspace |
| **Amazon Q** | `.amazonq/rules/` | Q Rules panel |
| **Kiro** | `.kiro/steering/` | Steering files |

In every case the `.aidlc-rule-details/` folder sits at a sibling level so the core rules can reference it. The `AGENTS.md` convention is now an emerging cross-tool standard (Codex, Cline, and Cursor all honor it), which makes Codex the "reference" integration for the open standard.

---

## 7. POC — Codex Integration

### 7.1 Sample project

A minimal **To-Do REST API** (`todo-api/`) was chosen because it is small enough to run end-to-end through all active phases in one sitting, yet has enough structure (CRUD, validation, persistence) to exercise the Inception → Construction flow meaningfully.

### 7.2 Setup steps

```bash
# 1. From the sample project root, run the setup script
cd todo-api
../setup-aidlc-codex.sh .

# This results in:
#   todo-api/AGENTS.md                <- core-workflow.md, renamed
#   todo-api/.aidlc-rule-details/     <- common/inception/construction/operations/extensions
```

Manual equivalent (if the GitHub API is rate-limited, download the release zip by hand):

```bash
cp ~/Downloads/aidlc-rules/aws-aidlc-rules/core-workflow.md ./AGENTS.md
mkdir -p .aidlc-rule-details
cp -R ~/Downloads/aidlc-rules/aws-aidlc-rule-details/* .aidlc-rule-details/
```

### 7.3 Running the workflow in Codex

1. Open the `todo-api/` folder in Codex (CLI or IDE).
2. Confirm Codex picked up `AGENTS.md` (it loads it automatically; you can ask "what instructions are active?").
3. Kick off with the trigger phrase:

   ```
   Using AI-DLC, build a simple To-Do REST API with create, list,
   complete, and delete operations, persisted to a local JSON file.
   ```
4. Codex enters **Inception**: it writes a requirements question file. Answer it.
5. Review and **approve** the generated requirements + design (gate 1).
6. Codex enters **Construction**: it proposes component design, then generates code + tests stage by stage. Approve each stage.
7. Inspect artifacts in `aidlc-docs/` and the progress in `aidlc-docs/aidlc-state.md`.

### 7.4 Expected generated layout

```
todo-api/
├── AGENTS.md
├── .aidlc-rule-details/
├── aidlc-docs/
│   ├── aidlc-state.md          # stage checklist
│   ├── audit.md                # raw, timestamped interaction log
│   ├── requirements/
│   └── design/
└── src/                        # the actual generated API + tests
```

---

## 8. Findings

**What worked well**
- Setup is genuinely trivial — one file rename + one folder copy. The `AGENTS.md` convention means zero Codex-specific configuration.
- The gated flow forces clarity. Codex asks structured questions *before* writing code, which surfaces ambiguous requirements early.
- The audit log + state file give a clean recovery point; you can stop and resume across sessions.
- Tool-agnosticism is real: the identical rules file dropped into Claude Code or Cursor produced the same phase behavior.

**Friction points**
- **Context length:** `core-workflow.md` plus loaded detail rules consume meaningful context. On long sessions Codex can drift; the repo's own guidance is to *clear context at every gate* rather than "compact" it.
- **GitHub API rate limits** on the release-download step in shared/CI environments — handle with an authenticated token or manual zip download.
- **Operations phase is a placeholder** — anything past build/test (deploy, monitor) is not yet covered, so it's not a full lifecycle tool yet.
- **Verbosity:** the strict audit/checkbox discipline produces a lot of bookkeeping output, which can feel heavy for trivial tasks.

---

## 9. Challenges & Improvements

| Challenge | Suggested improvement |
|---|---|
| Context bloat on long runs | Adopt the "reset context at each gate, commit + push first" discipline; keep units of work small. |
| Release download rate-limited | Use `GITHUB_TOKEN` for the API call, or vendor the rules into the repo and version-control them. |
| Heavy bookkeeping on tiny tasks | Use the adaptive plan to skip stages; reserve full AI-DLC for non-trivial features. |
| Operations gap | Pair AI-DLC (build) with existing CI/CD + IaC until the Operations phase matures. |
| Opt-in extensions easy to miss | Standardize a team `extensions/` set (e.g., security baseline) committed to the repo so every project inherits them. |

---

## 10. Recommendations for Existing Projects

1. **Start with greenfield features, not legacy refactors.** AI-DLC shines when defining *what* to build from scratch; on existing code, scope it to a single new feature.
2. **Version-control the rules.** Commit `AGENTS.md` and `.aidlc-rule-details/` so the methodology travels with the repo and the whole team gets the same behavior.
3. **Adopt the `AGENTS.md` standard.** Since it's honored by Codex, Cursor, and Cline, standardizing on it keeps you agent-portable.
4. **Layer a security extension.** Treat the shipped security baseline as a *template*, customize it to your org, and make it always-enforced.
5. **Codify the gate discipline.** Train the team to review at each gate and reset context between gates — this is where quality and reproducibility actually come from.
6. **Pilot, measure, then expand.** Run it on 2–3 features, compare review effort and defect rate vs. ad-hoc AI coding, then decide on broader adoption.

---

## 11. Expected Outcomes (mapped to the brief)

- ✅ **Understanding of structured AI-assisted development** — the phase/gate/audit model is documented above.
- ✅ **Hands-on Codex workflow execution** — sample To-Do API project + setup script + run steps provided.
- ✅ **Evaluation for future adoption** — findings, challenges, and a phased adoption recommendation in §8–§10.

---

## Appendix A — Quick Reference Card

```
Trigger:        "Using AI-DLC, <your intent>"
Codex file:     ./AGENTS.md  (= core-workflow.md)
Detail rules:   ./.aidlc-rule-details/
Artifacts:      ./aidlc-docs/
State:          ./aidlc-docs/aidlc-state.md
Audit log:      ./audit.md (raw + timestamped)
Phases:         Inception (WHAT) → Construction (HOW) → Operations (future)
Golden rule:    Approve at every gate; reset context between gates.
```