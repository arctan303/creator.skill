# Creovator · creator.skill

[简体中文](README.zh-CN.md)

**Help your coding agent understand the project, finish the task, and carry the right knowledge into the next session.**

Creovator is a project workflow for Codex and Claude Code. Describe the result you want; the agent uses your existing requirements, design conventions, and release practices to choose the work and verification that fit.

- **Less re-explaining.** Explicit project decisions become part of the relevant project documents, with their scope and source.
- **Work that fits the task.** A small fix stays small. Independent work can be delegated; consequential changes receive independent review.
- **Continuity you can inspect.** Current work, retired requirements, and verification evidence stay distinguishable when a new session takes over.

For example:

> AIWorker was removed from this product. Retire its unfinished verification tasks and update the current project notes. Keep the historical evidence. Also keep our design rule: settings changes use an inline save action.

The expected outcome is an updated current plan and design guidance. The removed feature's historical tests do not become today's work again. See the [illustrative walkthrough](docs/examples/project-continuity.md).

## Install 1.8.0

Download `creator-workflow.zip` and `creator-gateway.zip` from [release 1.8.0](https://github.com/arctan303/creator.skill/releases/tag/v1.8.0). Extract the gateway ZIP into a `creator-gateway` directory next to the workflow ZIP. The gateway directory should directly contain `SKILL.md` and `scripts/`.

From that download directory, with Python 3.10+ available:

```powershell
python creator-gateway/scripts/install_workflow.py --root "C:/path/to/your-project" --package "creator-workflow.zip"
```

Read the proposed changes, then apply the same operation:

```powershell
python creator-gateway/scripts/install_workflow.py --root "C:/path/to/your-project" --package "creator-workflow.zip" --apply
```

The project directory must exist. Preview changes before applying. The installer stops on local customization conflicts. For 1.6.0 or 1.7.0 with a valid receipt, use both new ZIPs and the **1.8.0 gateway installer**. A 1.5 upgrade also needs its matching old official ZIP. See the [quickstart](docs/quickstart.md) for details, Claude compatibility and the optional personal gateway.

Start a new session in the project. An ordinary conversation opens with `Creovator · 1.8.0`. Try this request.

> Read this project's current context and conventions. Add a CSV export to the existing results page using its current permissions. Make the normal implementation choices, ask me only about unresolved user experience or authorization boundaries, and show how you verified the result.

For substantial cleanup of an existing project, give `project-knowledge` a concrete goal.

> Reorganize our project documents. Merge duplicates, preserve unique evidence and fix references. Make the project purpose, current decisions, delivered work and next step clear from the existing entry.

## Design adaptation

Ask directly for a page improvement, design rules or an interactive prototype. The workflow uses [local design guidance](.creator/references/project-design.md) and respects project decisions. For deeper adaptation the gateway includes an optional [scenario library](design-library/README.md).

See the [usage guide](docs/design-adaptation.md) for new and existing projects. Installation and design adaptation are separate operations; upgrading the workflow does not rewrite project design documents.

## What is included

The release includes one `creator-workflow.zip` for project installation and one `creator-gateway.zip` containing the installer and optional personal skill. Both hosts share `AGENTS.md` and the canonical skills under `.agents/skills/`. Claude uses thin discovery adapters under `.claude/skills/`; there is no second translated policy tree or generated `CLAUDE.md`.

Public setup and examples are available in English and Chinese. The agent follows your conversation language and the language of existing project documents. The rules have one canonical source; bilingual documentation does not create two competing sets of instructions.

| You want to… | Start here |
| --- | --- |
| Install, upgrade, or update the gateway | [Quickstart](docs/quickstart.md) |
| See how project decisions survive a handoff | [Project continuity walkthrough](docs/examples/project-continuity.md) |
| Understand task sizing, risk, and evidence | [Shared workflow contract](.creator/references/workflow-contract.md) |
| Adapt an existing document structure | [Documentation migration guide](.creator/references/docs-migration-1.5.md) |
| Check actual implementation and validation status | [Project status](docs/README.md) |
| Contribute or inspect the current work | [Development plan](docs/DEV-PLAN.md) · [1.8 decisions and checks](docs/workflow-1.8.md) |

## Scope and evidence

Creovator supplies instructions, project knowledge practices, and local checking/install tools. It depends on the host agent's available tools and permissions. Installing files does not prove that a host has loaded them or that a real task will succeed.

The walkthrough is illustrative. Current validation and remaining host or behavior gaps are reported in [project status](docs/README.md); no adoption figures or productivity gains are claimed. Publishing, deploying, or changing another project requires the corresponding user authorization.

[MIT License](LICENSE)
