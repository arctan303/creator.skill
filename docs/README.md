# Current repository state

Creovator helps Codex and Claude Code users carry a project from one session to the next. The workflow keeps product decisions and evidence in the project, delegates routine engineering choices to the agent and asks the user about unresolved consequences. Prefer a focused check and an existing document over a new process.

- **Release baseline**. [1.7.0](validation/1.7-release.md) is the previous verified release. [Installation](quickstart.md) now targets [1.8.0](https://github.com/arctan303/creator.skill/releases/tag/v1.8.0). Confirm the tag and both assets on GitHub before using that version.
- **Release scope**. [1.8](workflow-1.8.md#local-workflow-update) covers orientation, cleanup, corrections, removal and lighter maintenance. [Independent advice, version identity and local UI design](workflow-1.8.md#workflow-review) have [local evidence](workflow-1.8.md#additional-verification). See the [plan](DEV-PLAN.md#active-work) for publication checks and field feedback.
- **Open issues**. The [manifest ordering finding](workflow-1.8.md#fb18-001-cross-platform-manifest-order-affects-byte-reproduction) remains separate. The [formal evaluation plan](tasks/workflow-eval-loop-20261112.md) is deferred. Synthetic tasks cannot establish long-term retention or live host behavior.

## Architecture and current work

| Task | Start here |
| --- | --- |
| Change agent behavior | [AGENTS.md](../AGENTS.md), 12 canonical [skills](../.agents/skills/), [shared rules](../.creator/references/workflow-contract.md). Claude adapters delegate to the same skills. |
| Maintain a project's documentation | [Project knowledge](../.agents/skills/project-knowledge/SKILL.md) and [legacy cleanup](../.creator/references/docs-migration-1.5.md). Keep one current entry and separate historical evidence. |
| Work on UI | [Project design](../.creator/references/project-design.md) covers local decisions, implementation and review without a gateway. The [nine full modules](../design-library/README.md) are optional sources for [deeper adaptation](design-adaptation.md). |
| Build and check | [Build and installation scripts](../scripts/), [runtime scripts](../.creator/scripts/) and [regressions](../tests/). Record feedback under [1.8](workflow-1.8.md). |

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
