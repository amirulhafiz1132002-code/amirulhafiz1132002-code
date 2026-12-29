# ♾️ AMRHZ — A Space to Explore

<p align="center">
  <img src="./assets/amrhz-cyberdeck.svg" alt="AMRHZ systems engineering visual" width="100%" />
</p>

<p align="center">
  <img src="./assets/ap1-mark.svg" alt="AP1 by AMRHZ" width="148" />
</p>

<p align="center">
  <strong>HUMAN × AI × SYSTEMS</strong><br/>
  <em>A space where people and AI can explore, learn, create and build together.</em>
</p>

<p align="center">
  <a href="https://amrhz-websites.amirulhafiz1132002.workers.dev/"><strong>MAIN WEBSITE ↗</strong></a> ·
  <a href="https://github.com/amirulhafiz1132002-code/AP1-ONE"><strong>AP1-ONE ↗</strong></a> ·
  <a href="https://github.com/amirulhafiz1132002-code/ap1-ecosystem"><strong>AP1 ECOSYSTEM ↗</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/PRINCIPLE-EVIDENCE%20%3E%20CLAIM-0b766e?style=for-the-badge" alt="Evidence over claim" />
  <img src="https://img.shields.io/badge/CONTROL-HUMAN--DIRECTED-16324f?style=for-the-badge" alt="Human directed" />
  <img src="https://img.shields.io/badge/ARCHITECTURE-MODULAR-234e52?style=for-the-badge" alt="Modular architecture" />
</p>

---

## ◈ 01 / THE VISION

**AMRHZ — A Space to Explore.**

AMRHZ is an evolving technology ecosystem built around the idea that humans and AI should be able to communicate, interact, explore, learn, create and assist through connected technologies.

The goal is not simply to build another application. It is to establish a shared environment where different applications, AI providers, tools and services can work together while preserving human intention, privacy, controlled autonomy and verifiable outcomes.

**Our direction**

- One ecosystem.
- Multiple entry points.
- Shared intelligence.
- Controlled integration.
- Human-directed progress.

## ◈ 02 / THE APPLICATION DIRECTION

# AP1ONE SPACE

**The planned Android application entry point into the AMRHZ ecosystem.**

AP1ONE SPACE is intended to bring ecosystem capabilities into an accessible application experience. It is not limited to a conventional AI chat interface.

| Space | Intended direction |
|---|---|
| **AI Space** | Interact with AI providers through text and other supported modalities |
| **Explore Space** | Discover knowledge, research, tools and learning resources |
| **Creation Space** | Support project, code and document workflows |
| **Connection Space** | Connect compatible providers, tools and services |
| **Knowledge Space** | Work with user-controlled context and memory |
| **Evolution Space** | Explore capabilities, progress and future integrations |

These are product directions, not claims that the features are already implemented or publicly available.

## ◈ 03 / ECOSYSTEM ARCHITECTURE

The diagram separates existing project components from planned or unverified connections. Solid grouping indicates project/repository boundaries; dashed arrows represent target integrations that must not be mistaken for live connections.

```mermaid
flowchart TB
    HUMAN["Human / User"]

    subgraph ENTRY["USER & PUBLIC ENTRY POINTS"]
        SPACE["AP1ONE SPACE<br/>Planned Android application"]
        WEBSITE["AMRHZ Website<br/>Website and documentation"]
        CONSOLE["AP1-WEB-Console<br/>Web operator workspace"]
    end

    subgraph AP1["AP1 PRODUCT & PLATFORM"]
        ONE["AP1-ONE<br/>Core baseline · Termux CLI"]
        ECOSYSTEM["AP1 Ecosystem<br/>Application / orchestration codebase"]
        HUB["AP1-BUILD-HUB<br/>Build coordination and telemetry specification"]
    end

    subgraph INTELLIGENCE["AI & KNOWLEDGE DEVELOPMENT"]
        AI13["AMRHZ-AI-13<br/>Local model and runtime experiments"]
        ARCH["AMRHZ Architecture Core<br/>Architecture and governance references"]
    end

    SYSBLOG["SYSBLOG<br/>History · evidence · decisions"]

    HUMAN --> SPACE
    HUMAN --> WEBSITE
    HUMAN --> CONSOLE

    SPACE -. "Target application integration" .-> ONE
    SPACE -. "Target service integration" .-> ECOSYSTEM
    CONSOLE -. "Target operator integration" .-> ECOSYSTEM
    ONE -. "Scoped API integration" .-> ECOSYSTEM
    ECOSYSTEM -. "Future AI provider integration" .-> AI13

    HUB -. "Evidence and build records" .-> AP1
    ARCH -. "Architecture guidance" .-> AP1
    SYSBLOG -. "Historical documentation" .-> AP1
```

### Component responsibilities and current evidence

| Project | Role | Publicly documented maturity |
|---|---|---|
| [AP1](https://github.com/amirulhafiz1132002-code) | Primary product direction and ecosystem | **IN DEVELOPMENT** |
| [AP1-ONE](https://github.com/amirulhafiz1132002-code/AP1-ONE) | Core foundation, scoped authorization and Termux CLI | **BASELINE ESTABLISHED · GATE 02 AUDIT IN PROGRESS** |
| [AP1 Ecosystem](https://github.com/amirulhafiz1132002-code/ap1-ecosystem) | Application, API and orchestration codebase | **IMPLEMENTED COMPONENTS / RUNTIME PARTIAL** |
| [AP1-WEB-Console](https://github.com/amirulhafiz1132002-code/AP1-WEB-Console) | Web operator and engineering workspace | **PARTIAL / RECONCILIATION REQUIRED** |
| [AMRHZ-AI-13](https://github.com/amirulhafiz1132002-code/AMRHZ-AI-13) | AI model, local inference and runtime development | **PARTIAL / EXPERIMENTAL** |
| [AMRHZ Website](https://github.com/amirulhafiz1132002-code/AMRHZ-Website) | Public website and ecosystem information | **WEBSITE REPOSITORY EXISTS** |
| [AP1-BUILD-HUB](https://github.com/amirulhafiz1132002-code/AP1-BUILD-HUB) | Build coordination, telemetry schema and evidence rules | **FOUNDATION / NO LIVE COLLECTORS** |
| [Architecture Core](https://github.com/amirulhafiz1132002-code/amrhz-architecture-core) | Architecture patterns and governance references | **DOCUMENTATION / PROPOSALS** |
| [SYSBLOG](https://github.com/amirulhafiz1132002-code/AMRHZAP1-REPOSITORY-SYSBLOG) | Development history, experiments and evidence archive | **DOCUMENTATION REPOSITORY** |
| **AP1ONE SPACE** | Planned user-facing Android experience | **PLANNED / NOT RELEASED** |

Projects are developed in separate repositories. Their presence in this portfolio does not establish a shared runtime, common deployment, live API connection or automatic synchronization.

## ◈ 04 / OVERALL DEVELOPMENT STATUS

**Portfolio checkpoint: 30 December 2026**

This is a manually maintained development snapshot based on repository records and reported test/inference evidence. It is not a live health monitor. Status is deliberately conservative where the latest state has not been independently re-audited.

| Workstream | Current position | Boundary |
|---|---|---|
| AMRHZ ecosystem vision | **ESTABLISHED** | Direction and project roles documented |
| AP1-ONE | **BASELINE ESTABLISHED · AUDIT IN PROGRESS** | Core source and Termux CLI baseline; Gate 02 publication/archive validation remains under audit; native Android app is not verified |
| AP1 Ecosystem | **PARTIAL** | Multiple code components documented; runtime and external integrations are not uniformly verified |
| AP1-WEB-Console | **PARTIAL** | React/FastAPI/MongoDB project exists; current end-to-end production state requires reconciliation |
| AMRHZ-AI-13 | **PARTIAL / EXPERIMENTAL** | Android GGUF CLI inference and Python adapter demonstrated; native C integration remains in development |
| AP1-BUILD-HUB | **FOUNDATION** | Schemas and operating model; live collectors and automated integrations are not established |\n| AMRHZ DRIVE | **PROPOSED · PRE-BUILD** | Planned local + external-cloud file management, project storage, versioning, backup and recovery; implementation not established |\n| AMRHZ TRACE | **PROPOSED · NOT IMPLEMENTED** | Planned evidence, collaboration ledger, integrity and state-reconciliation layer; implementation not established |\n| AMRHZ AUTO-SYNC / Git Manager | **PROPOSED · NOT IMPLEMENTED** | Planned Termux-to-storage sync and controlled Git repository interface; no automatic sync or Git Manager runtime is claimed |
| AMRHZ Website | **REPOSITORY ACTIVE** | Website source exists; deployment health is not measured by this profile |
| Architecture Core | **DOCUMENTATION** | Governance standards are proposed for review, not automatically enforced |
| SYSBLOG | **DOCUMENTATION / RESEARCH** | Historical and evidence records; not an application runtime |
| AP1ONE SPACE | **PLANNED** | Complete Android application implementation and public release not verified |
| Unified ecosystem | **NOT YET VERIFIED** | Cross-project runtime integration is not established |

### Selected verified development milestones

- **AP1-ONE:** an initial core source baseline and Termux CLI workflow have been established. Later publication work still requires reconciliation against the approved checkpoint.
- **AMRHZ-AI-13:** a local GGUF model has been executed through llama.cpp on Android ARM64. The Python CLI adapter passed its recorded test suite and real inference experiment.
- **AMRHZ-AI-13 native runtime:** C shim and Python ctypes integration files have been staged in the repository; source correction, compilation and native inference verification remain pending.
- **AP1-WEB-Console:** a React frontend and FastAPI backend with MongoDB and GitHub read-integration are documented in the repository. End-to-end production readiness is not claimed.
- **AP1-BUILD-HUB:** build-event schema and evidence rules are documented; live telemetry collectors and automated integrations are not established.\n- **AMRHZ DRIVE / TRACE:** architecture exploration is underway. The selected direction is a hybrid of AMRHZ-controlled storage and external cloud providers. The pre-build audit result has not yet been reconciled; no workspace creation, cloud connection, backup engine or sync implementation is claimed.\n- **AMRHZ AUTO-SYNC / Git Manager:** proposed capabilities only. File watching, cloud transfer, Git status/diff/history integration and approval-controlled Git writes have not been implemented or verified.

A milestone in one repository does not prove that the entire ecosystem is complete.

### Portfolio maturity map

```mermaid
flowchart TB
    subgraph FOUNDATION["FOUNDATION / DOCUMENTATION"]
        VISION["AMRHZ Vision<br/>ESTABLISHED"]
        ONE["AP1-ONE<br/>BASELINE ESTABLISHED"]
        ARCH["Architecture Core<br/>DOCUMENTATION"]
        BLOG["SYSBLOG<br/>DOCUMENTATION"]
        HUB["BUILD-HUB<br/>FOUNDATION"]
    end

    subgraph ACTIVE["ACTIVE IMPLEMENTATION"]
        API["AP1 Ecosystem<br/>PARTIAL"]
        WEB["AP1-WEB-Console<br/>PARTIAL"]
        AI["AMRHZ-AI-13<br/>PARTIAL / EXPERIMENTAL"]
        SITE["AMRHZ Website<br/>REPOSITORY EXISTS"]
    end

    subgraph FUTURE["PLANNED / NOT VERIFIED"]
        APP["AP1ONE SPACE<br/>PLANNED"]
        INTEGRATION["Unified cross-project runtime<br/>NOT VERIFIED"]
        RELEASE["Public integrated release<br/>NOT RELEASED"]
    end

    VISION --> ONE
    VISION --> API
    VISION --> WEB
    VISION --> AI
    ARCH -. "guidance" .-> ACTIVE
    HUB -. "future evidence collection" .-> ACTIVE
    BLOG -. "historical records" .-> FOUNDATION
    ONE -. "planned integration" .-> INTEGRATION
    API -. "planned integration" .-> INTEGRATION
    WEB -. "planned integration" .-> INTEGRATION
    AI -. "planned provider integration" .-> INTEGRATION
    SITE --> APP
    INTEGRATION --> RELEASE
    APP --> RELEASE
```

### Development lifecycle

```mermaid
flowchart LR
    A["AUDIT"] --> B["PRIORITIZE"]
    B --> C["PREPARE"]
    C --> D{"Approval required?"}
    D -->|"Yes"| E["HUMAN APPROVAL"]
    D -->|"No"| F["AUTHORIZED WORK"]
    E --> F
    F --> G["TEST"]
    G --> H["VERIFY"]
    H --> I["DOCUMENT"]
    I --> J["CHECKPOINT"]
    J --> B
```

**Current portfolio focus:** preserve working baselines; reconcile AP1-ONE Gate 02 and existing repository state; continue the AMRHZ-AI-13 native runtime experiment; and complete AMRHZ DRIVE / TRACE pre-build assessment before implementation. Cross-project integration remains evidence-gated.

A planned feature is not an implemented feature. A successful build is not proof of production readiness. Each milestone must have evidence.

## ◈ 05 / WHAT CAN BE USED OR TESTED TODAY?

Availability depends on the component, device, dependencies and access to its repository.

| Component | Current use boundary |
|---|---|
| llama.cpp GGUF inference | **Demonstrated** in the developer's Android/Termux environment |
| AMRHZ-AI-13 Python GGUF adapter | **Tested experimentally**; not a supported public application |
| AMRHZ-AI-13 native C runtime | **Not ready**; compile and native inference are pending |
| AP1-ONE CLI/core | **Developer testing** against the available baseline |
| AP1 Ecosystem code | **Repository-level implementation**; individual runtime capabilities have their own states |
| AP1-WEB-Console | **Development/reconciliation**; no general-user production guarantee |
| AMRHZ Website | **Website entry point**; availability should be checked at the live site |
| AP1ONE SPACE | **Not available for public installation** |\n| AMRHZ DRIVE / TRACE | **Not available as working products** | Architecture proposals only; no operational file service, backup, recovery, sync or Git Manager is claimed |

### Not yet offered as a complete public service

- A unified AP1 application connecting every project.
- A fully integrated autonomous AI agent.
- Guaranteed cross-device account synchronization and migration.
- A production public API with uptime guarantees.
- A multi-user platform with independently verified security isolation.
- A complete public installation, support and release process.

The current experiments are intended for controlled development and technical evaluation. Do not treat internal developer components as supported consumer services.

## ◈ 06 / ENGINEERING & GOVERNANCE

AMRHZ development follows a human-directed, evidence-first engineering model.

### Core principles

- `REAL STATE > UI SIMULATION`
- `EVIDENCE > CLAIM`
- `HUMAN INTENTION > AI ASSUMPTION`
- `VERIFICATION > BLIND TRUST`
- `STATE RECONCILIATION > STATE ASSUMPTION`
- `CHANGE BOUNDARY > UNCONTROLLED AUTONOMY`
- `PRIVACY & CONSENT > AUTOMATIC DATA USE`

### Controlled execution

```mermaid
flowchart TD
    A["Human Intent"] --> B["Interpret & Plan"]
    B --> C["Inspect Scope"]
    C --> D{"Approval Required?"}
    D -->|"Yes"| E["Human Approval"]
    D -->|"No"| F["Authorized Action"]
    E --> F
    F --> G["Collect Evidence"]
    G --> H["Verify Result"]
    H --> I["Reconcile Actual State"]
    I --> J["Checkpoint & Report"]
```

**Engineering workflow**

`AUDIT → PRIORITIZE → EXECUTE → VERIFY`

**Documentation workflow**

`PREPARE → REVIEW → APPROVE → PUBLISH → VERIFY`

AI can assist with research, design, coding, testing and analysis. AI does not automatically become the authority for user permissions, approvals or external actions.

## ◈ 07 / PROJECT DIRECTORY

| Project | Repository | Purpose |
|---|---|---|
| **AP1-ONE** | [Open repository](https://github.com/amirulhafiz1132002-code/AP1-ONE) | Core foundation and local execution control |
| **AP1 Ecosystem** | [Open repository](https://github.com/amirulhafiz1132002-code/ap1-ecosystem) | Application, API and orchestration codebase |
| **AMRHZ-AI-13** | [Open repository](https://github.com/amirulhafiz1132002-code/AMRHZ-AI-13) | AI runtime and model integration |
| **AP1-WEB-Console** | [Open repository](https://github.com/amirulhafiz1132002-code/AP1-WEB-Console) | Engineering and operator workspace |
| **AMRHZ Website** | [Open repository](https://github.com/amirulhafiz1132002-code/AMRHZ-Website) | Public website and ecosystem information |
| **AP1-BUILD-HUB** | [Open repository](https://github.com/amirulhafiz1132002-code/AP1-BUILD-HUB) | Build coordination and telemetry foundation |
| **Architecture Core** | [Open repository](https://github.com/amirulhafiz1132002-code/amrhz-architecture-core) | Architecture and governance references |\n| **AMRHZ DRIVE / TRACE** | *Design work documented in this profile; no dedicated public repository confirmed* | Proposed storage, backup, recovery, evidence and collaboration architecture |
| **SYSBLOG** | [Open repository](https://github.com/amirulhafiz1132002-code/AMRHZAP1-REPOSITORY-SYSBLOG) | Historical development records and evidence |

### Documentation & references

- [AMRHZ Tool Registry](docs/AMRHZ-TOOL-REGISTRY.md)
- [AMRHZ Current State](docs/AMRHZ-CURRENT-STATE.md)
- [Security Policy](SECURITY.md)
- [Human–AI Collaboration Protocol](https://github.com/amirulhafiz1132002-code/AMRHZ-AI-13/blob/main/docs/HUMAN_AI_COLLABORATION_PROTOCOL.md)
- [Profile repository history](https://github.com/amirulhafiz1132002-code/amirulhafiz1132002-code/commits/Amrhz/)

## ◈ 08 / PROFILE SIGNALS & TELEMETRY

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=amirulhafiz1132002-code&label=PROFILE%20VIEWS&color=0e7490&style=for-the-badge" alt="Profile views" />
  <img src="https://img.shields.io/github/followers/amirulhafiz1132002-code?label=FOLLOWERS&style=for-the-badge&logo=github&color=164e63" alt="GitHub followers" />
  <img src="https://img.shields.io/github/stars/amirulhafiz1132002-code?affiliations=OWNER%2CCOLLABORATOR&label=VISIBLE%20STARS&style=for-the-badge&color=0f766e" alt="Visible GitHub stars" />
  <img src="https://img.shields.io/github/last-commit/amirulhafiz1132002-code/amirulhafiz1132002-code/Amrhz?label=PROFILE%20UPDATED&style=for-the-badge&logo=git&color=334155" alt="Last profile commit" />
</p>

<p align="center">
  <a href="https://github.com/amirulhafiz1132002-code/amirulhafiz1132002-code/actions/workflows/eslint.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/amirulhafiz1132002-code/amirulhafiz1132002-code/eslint.yml?branch=Amrhz&label=PROFILE%20ESLINT%20CI&style=for-the-badge&logo=githubactions&logoColor=white" alt="Profile ESLint CI" />
  </a>
  <img src="https://img.shields.io/github/repo-size/amirulhafiz1132002-code/amirulhafiz1132002-code?label=PROFILE%20REPO%20SIZE&style=for-the-badge&color=475569" alt="Profile repository size" />
</p>

<p align="center">
  <img src="./profile/stats.svg" width="100%" alt="GitHub profile statistics" />
</p>

<p align="center">
  <img src="./profile/top-langs.svg" width="100%" alt="Most used programming languages" />
</p>

The two SVG cards are generated by the existing GitHub Actions workflow from GitHub's public API. They report repository and language statistics, not application usage, API traffic, AI inference, build health or AP1 runtime telemetry.

**Telemetry boundaries**

- Profile views are third-party counter data.
- Followers, repository stars, forks and language bytes are GitHub-derived signals.
- The profile statistics workflow reports whether its own generator/test job succeeds; it does not monitor other project repositories.
- AP1-BUILD-HUB currently documents a telemetry foundation, not live ecosystem-wide collection.

## ◈ 09 / SYSTEM MATURITY DEFINITIONS

| Label | Meaning |
|---|---|
| **CONCEPT** | An idea or direction; not implemented |
| **PLANNED** | A proposed implementation direction |
| **DEVELOPMENT** | Work exists and is actively being developed |
| **PARTIAL** | Some behavior exists, but the full scope is incomplete |
| **VERIFIED** | A defined behavior passed a relevant test with inspectable evidence |
| **LIVE** | Current runtime evidence confirms the specified service is operating |
| **BLOCKED** | A known issue or dependency prevents progress |
| **UNKNOWN** | Evidence is missing, stale or insufficient |

A status must be updated when new evidence becomes available. Old checkpoints should not be treated as proof of current runtime health. Status applies to a specific component and scope, not automatically to the entire ecosystem.

## ◈ 10 / PUBLIC CHANNELS

- [YouTube · @AMRHZ13](https://www.youtube.com/@AMRHZ13)
- [Instagram · @amrhz13](https://www.instagram.com/amrhz13)
- [X · @AMRHZ9](https://x.com/AMRHZ9)
- [Facebook · AMRHZ](https://www.facebook.com/share/1KiYVb1j4g/)
- [GitHub · AMRHZ](https://github.com/amirulhafiz1132002-code)

---

<p align="center">
  <strong>♾️ AMRHZ × AP1</strong><br/>
  <strong>A SPACE TO EXPLORE</strong><br/>
  Human × AI × Systems<br/>
  <sub>Build → Test → Verify → Improve → Evolve.</sub>
</p>

---

## ◈ 05 / LIVE DEVELOPMENT TRACKING

<p align="center">
  <img src="./tracking/live-tracker.svg" width="100%" alt="AMRHZ live repository development tracker" />
</p>

**Tracking scope:** this live collector observes only this profile repository. It does not monitor every AMRHZ/AP1 repository or measure application runtime health.

- [Tracking specification](docs/AMRHZ-LIVE-TRACKING.md)
- [Tracking implementation](tracking/README.md)
- [Latest machine-readable observation](tracking-data/latest-status.json)
- [Interactive HTML prototype](tracking/ui/index.html) — available after the UI file is added to this branch.

**Collection:** GitHub Actions is configured for 15-minute polling and manual dispatch. It records repository metadata, the latest non-bot commit, the latest Actions run, and an observation timestamp. The SVG is rendered from the same JSON snapshot.

**Activation boundary:** this workflow is still on `feat/amrhz-live-tracking-layer`. The repository default branch is `Amrhz`; scheduled collection and normal manual dispatch will not activate until the change is reviewed and merged into that default branch.

**Data integrity:** `NOT YET COLLECTED`, `UNKNOWN` and `PARTIAL` are valid states. API observations do not certify application health, tests, deployment availability or project completion.
