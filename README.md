# Nexora Intelligence

**Your Company Brain.**

Nexora Intelligence is an organisation-level, permission-aware, evidence-first AI assistant that knows company documentation, tickets, code and operational context, answers with citations, and keeps improving through reviewed human corrections.

**Current stage:** Phase 0 — Foundation.

## The product

Nexora Intelligence is designed to be used by any team member from Slack, VS Code or a web chat:

- Create an organisation instance from provided database data.
- Ingest Confluence, Jira, Git repositories, logs, incidents, runbooks, production-support plans and team structure.
- Use an ObjectGraph-style format (`.og`) so the assistant reads an index and fetches only the relevant section or paragraph instead of loading entire documents.
- Answer with source citations (document, page/section/node) and abstain when evidence is missing.
- Explain code and operations: what a function does, call paths, dependencies and evidence-linked root-cause hypotheses.
- Draft and create Jira tickets only after validation, preview and explicit human approval.
- Help new joiners find the right onboarding pages and resources.
- Improve when a person corrects an answer: corrections become versioned, reviewable, auditable knowledge updates with a rollback path.
- Stay safe: permissions and tenant isolation, no cross-team leakage, audit logs, no production changes without approval, and guardrails against unsupported actions.

## Target architecture

```text
DB / Confluence / Jira / Git / logs / incidents
        -> ingestion (extract, checksum, permissions, incremental sync)
        -> .og files (typed nodes, edges, in-file index)
        -> hybrid retrieval (index routing + keyword/vector, reranking)
        -> LLM provider (OpenAI or other) with retrieved evidence
        -> cited answer / grounded plan / ticket draft
        -> human approval, feedback, reviewed knowledge update
        -> better answers next time
```

## Roadmap

| Phase | Scope |
|---|---|
| 0. Foundation | FastAPI service, settings, `/health`, tests, Git repo |
| 1. Knowledge ingestion | PDF, DOCX, Markdown, text; headings, pages, tables, metadata |
| 2. Search and retrieval | Keyword + vector search, filters, reranking |
| 3. Evidence-first assistant | LLM provider interface, citations, abstain without evidence |
| 4. Code intelligence | Repo ingestion, symbol index, AST, call/dependency references |
| 5. Organisational connectors | Confluence, Jira, GitHub/GitLab, approved databases |
| 6. Operations intelligence | Logs, deployments, incidents, runbooks, postmortems |
| 7. Feedback and governed memory | Corrections, review, versioned knowledge, rollback |
| 8. Ticket workflow | Draft, validate, preview, approve, create via connector |
| 9. Interfaces and onboarding | Slack, VS Code/MCP, web chat, onboarding flows |
| 10. Enterprise hardening | Tenant isolation, RBAC/ABAC, audit, rate limits, evals |

## Phase 0 — Foundation

Built in this repository:

- FastAPI service in `main.py` with `/`, `/health`, `/about` and automatic `/docs`
- Environment-based settings in `config.py` (`NEXORA_*` variables, optional `.env`)
- Tests in `tests/` using `pytest` and `httpx`
- Dependency management with `uv` (`pyproject.toml` + `uv.lock`)
- Git baseline with no secrets committed

### Run locally

```bash
uv sync
uv run pytest
uv run fastapi dev
```

Then open:

- <http://127.0.0.1:8000/health>
- <http://127.0.0.1:8000/docs>
- <http://127.0.0.1:8000/about>

### Configuration

Copy `.env.example` to `.env` and adjust values:

```bash
cp .env.example .env
```

| Variable | Default | Purpose |
|---|---|---|
| `NEXORA_ENVIRONMENT` | `development` | Runtime environment name |
| `NEXORA_DEBUG` | `false` | Debug flag |
| `NEXORA_LOG_LEVEL` | `INFO` | Logging level |

## Interview summary

> "I'm building Nexora Intelligence, an organisation-level AI assistant that ingests docs, code, tickets and logs into an ObjectGraph-style index, retrieves evidence at page/section level, cites its sources, creates tickets only with human approval, and improves through reviewed corrections — with guardrails so it can't leak data or act without permission."
