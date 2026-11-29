# PhishFisher — Phase 0 Repository Assessment

**Date:** 2026-11-29 · **Scope:** read-only reconnaissance. Nothing in the repository was modified, and no GitHub resources were created or changed.

---

## 1. Current repository state

| Item | Finding |
|---|---|
| Local path | `E:\Projects\PhishFisher` |
| Current branch | `main` (only local branch) |
| Remote | `origin` → `https://github.com/ashuraweismann/PhishFisher.git`; only `refs/heads/main` exists remotely |
| Sync | `main` is up to date with `origin/main` (both at `516347a`) |
| History | 1 commit: `516347a first commit` (ashuraweismann, 2026-11-29), adds `README.md` only |
| Working tree | 1 untracked file: `.gitignore`. No staged or modified files. No stashes |
| `core.autocrlf` | `true` |

### File inventory

| File | Tracked? | Size | Contents / notes |
|---|---|---|---|
| `README.md` | Yes | 32 B | `# PhishFisher` — **UTF-16 LE with BOM** |
| `AGENTS.md` | **No (ignored)** | 50 KB | The project instruction document (read in full, 1,398 lines) |
| `.gitignore` | No (untracked) | 9 B | One line, `AGENTS.md`, with no trailing newline |

There is no application code, notebooks, dependency manifests, tests, CI, docs, datasets or model artifacts.

### Local toolchain (detected)

| Tool | Status |
|---|---|
| Python | 3.14.7 (`python`, `py`) |
| uv | 0.13.8 |
| pip | 26.2.1 |
| Node.js | v24.11.1 |
| npm | Installed, but `npm.ps1` is **blocked by the PowerShell execution policy** (`npm.cmd` should still work) |
| GitHub CLI (`gh`) | Not installed |

### GitHub remote state

I tried to list existing issues through the GitHub MCP server (read-only), but the call failed with `unexpected EOF` from `api.github.com/graphql`. **I could not check for existing issues, Projects, labels or milestones.** I will re-check before drafting anything on GitHub so no duplicates get created.

---

## 2. Work that must be preserved

1. **`AGENTS.md`**: the authoritative instruction file. Never overwrite or restructure it.
2. **`README.md`**: tracked and pushed. Small, but it belongs to the public history.
3. **`.gitignore`**: your local, uncommitted intent to keep `AGENTS.md` out of Git. Extend it; don't replace it.
4. **Commit `516347a` on `main`/`origin/main`**: shared history. Don't rewrite it or force-push.

---

## 3. Gap analysis vs. proposed architecture (AGENTS.md §6)

| Area | Proposed | Present | Gap |
|---|---|---|---|
| Root files | AGENTS, README, LICENSE, .gitignore, .env.example, pyproject.toml, requirements.txt, Makefile | AGENTS (ignored), README (placeholder), .gitignore (minimal) | LICENSE, .env.example, pyproject, requirements/lock, Makefile (or PowerShell task equivalent), .gitattributes |
| `docs/` | architecture, research, security, api, project-management | — | All missing |
| `research/` | datasets (raw/interim/processed/manifests), notebooks 01–12, experiments, scripts | — | All missing |
| `ml_engine/` | preprocessing, feature extraction, models, evaluation, calibration, explainability, inference, registry | — | All missing |
| `backend/` | FastAPI app + tests (unit/integration/security) | — | All missing |
| `frontend/` | React + TS + Tailwind | — | All missing |
| `scripts/` | setup/run (sh + ps1) | — | All missing |
| `.github/` | issue templates, PR template, CI | — | All missing |
| Branches | `main`, `dev`, `feature/*`… | `main` only | `dev` missing |

**Duplicated components:** none, because there is nothing to duplicate. This is effectively a greenfield repository, so following the §6 layout won't conflict with existing code.

---

## 4. Findings and risks

| # | Finding | Impact | Recommendation |
|---|---|---|---|
| F1 | **`README.md` is UTF-16 LE.** Git stores it as binary (`Bin 0 -> 32 bytes`) | GitHub diffs and rendering break; tooling inconsistency | Re-encode to UTF-8 in the first docs/chore change (**modifies an existing file, so it needs your approval**) |
| F2 | **`AGENTS.md` is git-ignored** | The primary instruction document isn't versioned or shared. Changes to rules leave no audit trail | **Your decision:** track it (recommended for traceability) or keep it local on purpose (e.g. privacy). If it stays local, keep a backup |
| F3 | `.gitignore` is untracked and minimal | No protection yet for `.env`, venvs, datasets, model weights, local DBs, OAuth tokens | Replace with a full ignore set that **keeps your `AGENTS.md` rule** (or drops it, depending on F2) |
| F4 | No LICENSE | Blocks clear reuse terms and matters for academic publication and dataset-derived artifacts | **Your decision:** choose a license (e.g. MIT, Apache-2.0, or "all rights reserved" for now) |
| F5 | **Python 3.14** is the only interpreter | TensorFlow and some ML/DL wheels (and possibly SHAP/XGBoost builds) may not support 3.14 yet | Pin the project to **Python 3.12** via `uv python install 3.12` + `.python-version`. Colab uses its own runtime anyway |
| F6 | `core.autocrlf=true`, no `.gitattributes` | Mixed line endings across `.sh`/`.ps1`/notebooks | Add `.gitattributes` (`* text=auto`, `*.sh eol=lf`, `*.ps1 eol=crlf`, `*.ipynb` handling) |
| F7 | npm blocked by the PowerShell execution policy | Frontend tooling friction (Phase 6) | Use `npm.cmd`, or you set `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. **Your call; I won't change system policy** |
| F8 | `gh` CLI missing; GitHub MCP call failed | Can't verify or create issues/Projects right now | Retry MCP, or install `gh` (`winget install GitHub.cli`) and authenticate as **you**. You may need to create the Project board yourself in the UI |
| F9 | No `dev` branch | Branch model in §3.2 isn't set up yet | Create `dev` from `main` locally. **Pushing it needs your approval** |
| F10 | Public repo visibility unknown | Datasets and email samples must never be committed | Confirm visibility; add pre-commit secret scanning (e.g. `detect-secrets`/`gitleaks`) in Phase 0 |

---

## 5. Owner decisions (recorded 2026-11-29)

| # | Topic | Decision |
|---|---|---|
| 1 | `AGENTS.md` | Stays git-ignored on purpose (F2) |
| 2 | License | MIT (F4) |
| 3 | Python | Pin to 3.12 using uv (F5) |
| 4 | README | Re-encode to UTF-8: approved (F1) |
| 5 | GitHub Project | Agent creates it using the owner's existing GitHub login (F8) |
| 6 | `dev` branch | Create locally: approved. Pushing needs separate approval (F9) |
| 7 | Backlog | Owner to approve before any issue is created |

---

## 6. Phased implementation plan (summary)

```mermaid
flowchart LR
  P0["P0 Foundation"] --> P1["P1 Datasets"] --> P2["P2 ML experiments"]
  P0 --> P3["P3 Parser + Analysis API"]
  P2 --> P3
  P3 --> P4["P4 Threat intel"] --> P5["P5 Risk engine + dry-run response"]
  P5 --> P6["P6 Dashboard"] --> P7["P7 Gmail live + hardening"]
```

P1–P2 (research) and P3 (parser) can run in parallel once P0 is done. Live Gmail modification (P7) stays behind an explicit approval gate.

---

## 7. Proposed GitHub Projects setup

**Fields** (from AGENTS §4.2): Status (Backlog/Ready/In Progress/In Review/Blocked/Done), Priority (P0–P3), Area, Type, Iteration, Size.
**Views:** Roadmap, Board, Research, Engineering, Bugs & Security.
**Milestones:** `M0 Foundation`, `M1 Dataset Engineering`, `M2 ML Experiments`, `M3 Parser & Analysis API`, `M4 Threat Intelligence`, `M5 Risk & Response`, `M6 Dashboard`, `M7 Gmail Live & Hardening`.
**Labels:** `area:*`, `type:*`, `priority:*`, plus `approval-gate` and `security`.

---

## 8. Proposed backlog (draft issues; none created)

Sizes: XS < 1 h, S ≈ 1–3 h, M ≈ 3–8 h, L ≈ 2–4 days, XL > 1 week (at roughly 1 h/day).

### M0 — Foundation

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 1 | Document repository assessment (this report) | Documentation | Documentation | P0 | XS | `docs/project-management/repository-assessment.md` committed on a `docs/` branch |
| 2 | Repository hygiene: `.gitignore`, `.gitattributes`, README UTF-8, LICENSE | DevOps | Chore | P0 | S | README renders on GitHub. Ignore rules cover `.env`, venvs, datasets, models, DBs, tokens, caches. Line-ending policy defined. LICENSE per your decision |
| 3 | Finalize requirements and architecture docs | Documentation | Documentation | P0 | M | `system-overview.md`, `data-flow.md`, `threat-model.md`, ADR-0001 (modular monolith) reviewed by you |
| 4 | Python environment, lint, type check and test baseline | DevOps | Chore | P1 | S | `pyproject.toml` (Python 3.12, uv), ruff + mypy + pytest configured, a trivial passing test, `.env.example` |
| 5 | Dev scripts (PowerShell first; sh optional) | DevOps | Chore | P2 | XS | `scripts/setup_dev.ps1` sets up the env reproducibly |
| 6 | CI workflow (lint, type check, tests) | DevOps | Chore | P1 | S | `.github/workflows/ci.yml` passes on PRs to `dev`/`main` |
| 7 | Issue and PR templates | DevOps | Chore | P2 | XS | Templates include security/privacy and test-evidence sections |
| 8 | Secret scanning and pre-commit hooks | Security | Security | P1 | S | Pre-commit runs ruff + secret scan. No secrets in history |
| 9 | Set up GitHub Project board, fields, views, milestones, labels | DevOps | Chore | P0 | S | Board matches §7. **Done by you or with your approval** |

### M1 — Dataset Engineering

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 10 | Dataset source register and license review | Research | Research | P0 | M | `dataset-register.md` covers provenance, license, labels, fields and limitations for each candidate. Each one marked approved/rejected by you |
| 11 | Label policy and mapping document | Research | Research | P0 | S | Binary 0/1 policy. Explicit treatment of spam/fraud/scam vs. phishing |
| 12 | Reproducible acquisition scripts and manifests | Research | Feature | P1 | M | `acquire_datasets.py` with checksums. Manifests committed, raw data ignored |
| 13 | Dataset validation and leakage audit notebook | Research | Experiment | P0 | M | Reports missingness, exact/near duplicates, class balance and source distribution. Split strategy documented |
| 14 | Build a versioned processed dataset with leakage-resistant splits | Research | Feature | P1 | M | Deterministic split (seeded, dedup-before-split, source-aware). Cross-dataset holdout defined |

### M2 — ML Experiments

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 15 | Experiment protocol and metadata tracking | ML | Research | P1 | S | `experiment-protocol.md`. Every run logs config, seed, versions and metrics (§8.4) |
| 16 | TF-IDF + LR / NB / Linear SVM baselines | ML | Experiment | P1 | M | Precision, recall, F1, PR-AUC, FPR, FNR and confusion matrix on shared splits |
| 17 | Structured feature extraction (headers/URLs/attachments) for research | ML | Feature | P1 | M | Feature groups evaluated separately. Missing values tracked, never fabricated |
| 18 | Random Forest and XGBoost benchmarks | ML | Experiment | P1 | M | Same splits and metrics as #16 |
| 19 | Choose primary DL framework (small prototype) | ML | Research | P1 | S | ADR comparing TF/Keras and PyTorch |
| 20 | ANN/MLP candidate | ML | Experiment | P1 | M | Compared against tree models on identical features and splits |
| 21 | LSTM/BiLSTM and DistilBERT evaluation (if justified) | ML | Experiment | P2 | L | Colab GPU. Includes latency and calibration |
| 22 | Calibration, threshold selection and error analysis | ML | Experiment | P1 | M | Calibration curves. Validation-based thresholds with documented FP/FN trade-off |
| 23 | Model comparison report | ML | Documentation | P1 | S | `model-evaluation.md` including cross-dataset results |
| 24 | Model export and inference interface | ML / Backend | Feature | P1 | M | Versioned artifact + preprocessing metadata. `ml_engine/inference` interface with tests |

### M3 — Parser & Analysis API

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 25 | Safe `.eml` / raw email parser | Backend / Security | Feature | P1 | M | Size and MIME-part limits. Malformed-MIME tests. Synthetic fixtures only |
| 26 | URL extraction and static analysis | Backend / Security | Feature | P1 | M | No network fetches. href/text mismatch, punycode, IP hosts |
| 27 | Attachment metadata and static indicators | Backend / Security | Feature | P1 | M | SHA-256, real type vs. extension, double extensions, archive limits |
| 28 | HTML sanitization for preview | Security | Security | P1 | S | No scripts and no remote content. Security tests |
| 29 | FastAPI skeleton + manual email-analysis endpoint | Backend | Feature | P1 | M | `.eml` upload, raw paste and body-only paste return structured evidence |

### M4 — Threat Intelligence

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 30 | Provider interface and normalized outcomes | Threat Intel | Feature | P2 | S | malicious / suspicious / clean / unknown / error. Mock provider |
| 31 | Provider terms and privacy review (VT, URLhaus, PhishTank) | Threat Intel / Security | Research | P2 | S | Documented. **Your approval needed before any live calls** |
| 32 | Hash/URL lookup adapters with timeout, cache and rate limit | Threat Intel | Feature | P2 | M | Timeouts map to `unknown`. Mocked integration tests |

### M5 — Risk & Response

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 33 | Incident, audit and data model (SQLite + SQLAlchemy + migrations) | Backend | Feature | P1 | M | Tables from §12. State-transition tests |
| 34 | Deterministic risk aggregation and policy engine | Backend / Security | Feature | P1 | M | Configurable weights. Rules from §11.2 covered by tests |
| 35 | Dry-run response workflow and false-positive restore | Response | Feature | P2 | M | Idempotent. Every action audited. No Gmail writes |

### M6 — Dashboard

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 36 | Frontend scaffold (React + TS + Tailwind) | Frontend | Chore | P2 | S | Builds in CI |
| 37 | Overview and Email Analysis pages | Frontend | Feature | P2 | L | Evidence-based results. Loading, error and empty states |
| 38 | Incidents, Quarantine, Threat Intel and Model Performance pages | Frontend | Feature | P2 | L | Restore flow included. Accessibility checks |
| 39 | Playwright E2E for critical flows | Frontend / QA | Feature | P1 | M | Upload → analysis → incident → restore |

### M7 — Gmail Live & Hardening

| # | Title | Area | Type | Pri | Size | Acceptance criteria |
|---|---|---|---|---|---|---|
| 40 | Gmail OAuth read-only + secure token storage | Email Ingestion | Feature | P2 | M | `gmail.readonly` only. Tokens in the OS credential store. **Scope approval gate** |
| 41 | Incremental sync via `history.list` + duplicate handling | Email Ingestion | Feature | P2 | M | Handles an expired history ID. Idempotent |
| 42 | Push notifications (`users.watch`) + renewal | Email Ingestion | Feature | P3 | M | Daily renewal. Sync fallback |
| 43 | **Gmail modify / quarantine (approval gate)** | Security / Response | Security | P0 gate | M | Only after your explicit approval of the scope and policy |
| 44 | End-to-end security, privacy and recovery test pass | Security / QA | Security | P1 | M | Covers the §14 security test list |

---

## 9. Recommended first steps after approval

1. Settle the decisions in §5.
2. Create the `dev` branch locally, then `docs/repository-assessment` and `chore/repo-hygiene` branches for issues #1 and #2.
3. Retry GitHub access (MCP or `gh`), check for duplicates, then create the issues and milestones you approve.
