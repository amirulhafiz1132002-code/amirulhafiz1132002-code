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

These are product directions, not claims that the features are already implemented.

## ◈ 03 / ECOSYSTEM ARCHITECTURE

The following diagram represents the **target architecture**. It describes intended responsibilities and integration boundaries, not proof that every connection is already operational.

```mermaid
flowchart TB
    HUMAN["Human / User"]

    subgraph ENTRY["USER & PUBLIC ENTRY POINTS"]
        SPACE["AP1ONE SPACE<br/>Planned Android Application"]
        WEB["AMRHZ Website<br/>Public Gateway"]
        CONSOLE["AP1-WEB-Console<br/>Operator Workspace"]
    end

    subgraph PLATFORM["AP1 PLATFORM"]
        CORE["AP1-ONE<br/>Core · Local Authorization · Termux"]
        API["AP1 Ecosystem<br/>API · Orchestration · Integration"]
    end

    AI["AMRHZ-AI-13<br/>AI Runtime Provider"]

    HUMAN --> SPACE
    HUMAN --> WEB
    HUMAN --> CONSOLE

    SPACE -. "Local capabilities" .-> CORE
    SPACE -. "Remote integration" .-> API
    CONSOLE -. "Operator interface" .-> API
    CORE -. "Scoped requests" .-> API
    API -. "AI requests" .-> AI
```

### Component responsibilities

| Component | Responsibility |
|---|---|
| **AMRHZ Website** | Public identity, discovery and ecosystem gateway |
| **AP1ONE SPACE** | Planned Android user experience |
| **AP1-ONE** | Core foundation, local authorization, scoped grants and Termux interface |
| **AP1 Ecosystem** | Shared API, orchestration and integration control plane |
| **AMRHZ-AI-13** | Intelligence and model-runtime development |
| **AP1-WEB-Console** | Operator and engineering workspace |
| **SYSBLOG** | Historical development record and evidence archive |

The ecosystem should integrate through clear contracts rather than forcing every component to use the same programming language or framework.

## ◈ 04 / DEVELOPMENT STATUS

<sub>Public development overview — status labels describe the documented development direction, not automatic live monitoring.</sub>

| Area | Current documented position |
|---|---|
| AMRHZ ecosystem vision | **ESTABLISHED** |
| AP1-ONE core foundation | **DEVELOPMENT** |
| AP1 Ecosystem API and orchestration | **DEVELOPMENT** |
| AMRHZ-AI-13 runtime | **DEVELOPMENT / PARTIAL** |
| AP1-WEB-Console | **EXISTING PROJECT — RECONCILIATION REQUIRED** |
| Integration architecture TS-02 | **APPROVED SPECIFICATION** |
| Identity & authorization TS-03 | **APPROVED SPECIFICATION** |
| API contracts TS-04 | **APPROVED SPECIFICATION** |
| Android architecture TS-05 | **PREPARED — REVIEW PENDING** |
| AP1ONE SPACE APK implementation | **NOT STARTED / NOT VERIFIED** |
| Production release | **FUTURE MILESTONE** |

### Development lifecycle

```mermaid
flowchart LR
    A["DISCOVERY"] --> B["FOUNDATION"]
    B --> C["ARCHITECTURE"]
    C --> D["INTEGRATION"]
    D --> E["ANDROID IMPLEMENTATION"]
    E --> F["TEST & VERIFY"]
    F --> G["PRODUCTION PREPARATION"]
    G --> H["RELEASE"]
```

**Current focus:** strengthen the foundation, reconcile existing components, complete the application architecture review and prepare a verifiable path toward Android implementation.

A planned feature is not an implemented feature. A successful build is not proof of production readiness. Each milestone must have evidence.

## ◈ 05 / ENGINEERING & GOVERNANCE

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

## ◈ 06 / PROJECT DIRECTORY

Explore the repositories that contribute to the ecosystem.

| Project | Purpose |
|---|---|
| [AP1-ONE](https://github.com/amirulhafiz1132002-code/AP1-ONE) | Core foundation and local execution control |
| [AP1 Ecosystem](https://github.com/amirulhafiz1132002-code/ap1-ecosystem) | Shared API and orchestration |
| [AMRHZ-AI-13](https://github.com/amirulhafiz1132002-code/AMRHZ-AI-13) | AI runtime and model integration |
| [AP1-WEB-Console](https://github.com/amirulhafiz1132002-code/AP1-WEB-Console) | Engineering and operator workspace |
| [AMRHZ Website](https://github.com/amirulhafiz1132002-code/AMRHZ-Website) | Public website and ecosystem information |
| [Architecture Core](https://github.com/amirulhafiz1132002-code/amrhz-architecture-core) | Architecture foundations |
| [SYSBLOG](https://github.com/amirulhafiz1132002-code/AMRHZAP1-REPOSITORY-SYSBLOG) | Historical development records |

### Documentation & references

- [AMRHZ Tool Registry](docs/AMRHZ-TOOL-REGISTRY.md)
- [AMRHZ Current State](docs/AMRHZ-CURRENT-STATE.md)
- [Security Policy](SECURITY.md)
- [Human–AI Collaboration Protocol](https://github.com/amirulhafiz1132002-code/AMRHZ-AI-13/blob/main/docs/HUMAN_AI_COLLABORATION_PROTOCOL.md)
- [Profile repository history](https://github.com/amirulhafiz1132002-code/amirulhafiz1132002-code/commits/Amrhz/)

## ◈ 07 / PROFILE SIGNALS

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

<sub>Profile counters and statistics are external or GitHub-derived profile signals. They are not AP1 runtime telemetry, application usage metrics or proof of production status. The CI badge reports only the linked profile workflow.</sub>

## ◈ 08 / SYSTEM MATURITY DEFINITIONS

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

A status must be updated when new evidence becomes available. Old checkpoints should not be treated as proof of current runtime health.

## ◈ 09 / PUBLIC CHANNELS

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
