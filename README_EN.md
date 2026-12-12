# Personal Agent Workflow · PAW

[中文](README.md) · **English** | [Workflow](Workflow.md) · [Optional CLI](paw.py)

Give your coding agent a place to find project entry points, test commands, and engineering decisions across sessions. PAW guides the agent through adapting those instructions to your repository.

A wording fix may need only a display check and a diff review. A save migration calls for compatibility and recovery tests on a copy. **The depth of the workflow follows the risk of the change.**

## Quick start

1. Download [Workflow.md](Workflow.md). Open your target project in a coding agent that can read and edit project files. The workflow and generated templates are currently in Chinese.
2. Attach the file and send this prompt.

> Configure PAW for this project using the attached Workflow.md. Check the repository root, existing instructions, and uncommitted changes. Preserve local conventions. Add verified entry points, validation commands with their sources, and only relevant modules. Write the guidance in the project's language. Edit only project instructions and necessary workflow docs. Do not change product code, install dependencies, or commit. Report changes, evidence, and anything unverified.

3. Review the diff. Check working directories, commands, and existing rules. Start a **fresh session without the attachment** in the same project and ask the following.

> Answer without editing files. Where would you start a local bug fix, and what command would you use to verify it? What extra checks would a data migration require? Cite the project guidance.

Compare the answer with the repository. If the agent has to search manually, check the supported instruction filename, working directory, and local overrides. A correct answer alone does not prove automatic loading.

Markdown is enough for setup. Afterward, describe tasks normally. The target project can operate independently of this repository.

## What goes into the project

A game project might use the following layout. Keep common instructions at the entry point and link to details as needed. Adapt paths to the existing project and client.

```text
AGENTS.md                         Entry points, checks, and core rules
└─ Links to docs/agent-workflow/
   ├─ research.md                 Technology choices and reuse
   ├─ delivery.md                 Debugging, delivery, and recovery
   └─ game.md                     Gameplay and save compatibility
```

Small projects can keep just the core. Compared with pasting a long prompt each session, repository instructions let you review, update, and revert conventions alongside code. Tools, tests, and CI remain responsible for enforcement.

## How a task runs

```mermaid
flowchart LR
    A[Define goal and risk] --> B{Existing solution fits?}
    B -->|Yes| C[Adapt and implement]
    B -->|Unclear| D[Research the decision]
    D --> C
    C --> E{Verify behavior}
    E -->|Fail| F[Diagnose]
    F --> C
    F -->|Invalid assumption| D
    E -->|Pass| G[Report evidence and update relevant docs]
```

| Task | Expected behavior |
| --- | --- |
| S0 · Fix a label | Check the display and final diff |
| S1 · Fix corrupted filenames | Reproduce with Chinese characters and spaces, then retest ordinary names |
| S2 · Add batch export | Inspect existing export logic and verify file contents, collisions, and partial failures |
| S3 · Migrate old data | Rehearse upgrade, interruption, and rollback on an isolated copy. Confirm authorization |

Reassess risk as evidence changes. Identify blockers and continue independent safe work. Distinguish a successful build from observed user behavior.

## Modules

| Module | Use when | Focus |
| --- | --- | --- |
| `core` | Every project | Scope, risk, permissions, evidence |
| `research` | Choosing technology | Reuse, adapt, or build. Stop when evidence settles the decision |
| `delivery` | Cross-module changes, debugging, migrations | Reproduction, regression checks, recovery |
| `game` | Games and mods | Input, state sync, playtesting, save compatibility |
| `web` | Pages and APIs | Real interactions, failure recovery, state after reload |
| `agent` | The product includes an agent | Tool permissions, stop conditions, behavior evaluation |
| `science` | Research and data analysis | Provenance, denominators, reproducibility |

## Optional CLI

To preview the standard Chinese templates, place [paw.py](paw.py) beside [Workflow.md](Workflow.md). Run these commands there with Python 3.9+ and the standard library.

```sh
python paw.py draft ./draft-game --modules research delivery game
python paw.py check ./draft-game --modules research delivery game
```

- `draft` requires a new directory. Keep it separate from the target repository. Ask your agent to add project facts and merge the draft.
- `check` compares selected standard blocks and entry links. Omit `--modules` for core only in either command. You can check an existing repository that uses the default layout.
- Exit code 0 means the selected text checks passed. Translations and local edits can trigger differences. Review them before changing anything. The CLI cannot validate commands, resolve policy conflicts, or confirm automatic loading.

## Maintenance and roadmap

For upgrades, give the new Workflow.md to the agent and ask it to compare the previous version, local edits, and new rules. Preserve customizations and review the diff. Updating this file alone leaves existing projects unchanged.

**Version 1.0** is ready for trials. Planned work includes real project examples, CLI regression tests, and controlled workflow comparisons. The evaluation guide at the end of [Workflow.md](Workflow.md) covers first-pass acceptance, time, and human intervention. Productivity gains remain unverified.

[Report a problem or share a case](https://github.com/GeminixYue/Personal-Agent-Workflow/issues) with the project type, agent, expected behavior, and observed result. Remove private code and credentials.

## License

The code and documentation are available under the [MIT License](LICENSE). For citation details, see [CITATION.cff](CITATION.cff).
