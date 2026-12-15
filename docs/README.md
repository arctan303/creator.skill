# Current repository state

Creovator helps Codex and Claude Code users carry a project from one session to the next. The workflow keeps product decisions and evidence in the project, delegates routine engineering choices to the agent and asks the user about unresolved consequences. Prefer a focused check and an existing document over a new process.

- [**1.8.0**](https://github.com/arctan303/creator.skill/releases/tag/v1.8.0) shipped on 2026-12-15. The [release checks](validation/1.8-release.md) cover the tag, both public ZIPs, fresh installation and upgrade from 1.7.0. See [installation](quickstart.md).
- [1.8 changes](workflow-1.8.md#local-workflow-update) cover session context, cleanup, corrections, removal and lighter maintenance. The [workflow review](workflow-1.8.md#workflow-review) covers independent advice, version identity and local UI design. [Current work](DEV-PLAN.md#active-work) follows real use.
- [Manifest key order](workflow-1.8.md#fb18-001-cross-platform-manifest-order-affects-byte-reproduction) still varies by platform. The [formal evaluation plan](tasks/workflow-eval-loop-20261112.md) remains deferred. [Synthetic tasks](workflow-1.8.md#additional-verification) cannot establish long-term retention or live host behavior.

## Architecture and current work

| Task | Start here |
| --- | --- |
| Change agent behavior | [AGENTS.md](../AGENTS.md), 12 canonical [skills](../.agents/skills/), [shared rules](../.creator/references/workflow-contract.md). Claude adapters delegate to the same skills. |
| Maintain a project's documentation | [Project knowledge](../.agents/skills/project-knowledge/SKILL.md) and [legacy cleanup](../.creator/references/docs-migration-1.5.md). Keep one current entry and separate historical evidence. |
| Work on UI | [Project design](../.creator/references/project-design.md) covers local decisions, implementation and review without a gateway. The [nine full modules](../design-library/README.md) are optional sources for [deeper adaptation](design-adaptation.md). |
| Build and check | [Build and installation scripts](../scripts/), [runtime scripts](../.creator/scripts/) and [regressions](../tests/). Record [field feedback](workflow-1.8.md#capture-during-ordinary-use) once per issue. |

## Repository conventions

Branch cleanup (user correction, 2026-11-12): after a task or release is complete, remove its unused temporary local branches and any corresponding remote branches once their commits are merged into the retained target and no active worktree or task uses them. Preserve unmerged or active work; cleanup does not rewrite release tags or authorize another release.

Pushing a VERSION change to main triggers publication. Each release requires its own authorization. Editing the English-first bilingual GitHub About description or topics does not authorize changing the homepage. The 1.7 readback found `https://blog.arcinks.com/post/52` and made no metadata changes. See [the earlier correction](workflow-1.7.md).

## Validation entry points

Use Python 3.10+ and confirm the interpreter on Windows. Build scripts write to `dist/`.

```text
python .creator/scripts/evaluate_prompt_cases.py
python -B -m unittest discover -s tests -v
python scripts/build_release.py
python scripts/verify_build.py
python .creator/scripts/check_docs.py --root . --require-complete
```

## Earlier evidence

[1.7 field findings](workflow-1.7.md) · [1.7 local checks](tasks/1.7-local-candidate-20261112.md) · [design adaptation](tasks/design-library-20261111.md) · [1.6 decisions and release](workflow-1.6.md) · [application-link migration](validation/1.6-mail-upgrade.md) · [1.5 history](workflow-optimization.md). Historical test gaps alone do not reopen retired tasks.
