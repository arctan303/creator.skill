# Project knowledge contract

## Responsibility and boundaries

This skill maintains the lifecycle of knowledge already supplied or established during the task. It does not choose product behavior, design a new interface, implement a release, or evolve the global workflow. Those activities retain their own skills and authorization. Routine implementation still updates its affected documents; this skill is useful when conventions, replacements or document responsibilities need reconciliation.

Use the repository's existing language and naming. Do not add translated copies of authoritative rules solely because the conversation uses another language. A requested bilingual user guide can have translations; the instruction source and replacement relationships remain unambiguous.

## Classification and capture

| Kind | Capture trigger | Home and limits |
| --- | --- | --- |
| Explicit project convention | The user states a repeatable preference or corrects a project rule; “remember” is not required | Existing design/development/release document. Preserve actual scope, reason and explicit exceptions. No three-event threshold. |
| Verified fact | Code, configuration or a result establishes current behavior | Current-state entry or relevant topic, with code/environment baseline when material. Not proof of the desired behavior or permanent policy. |
| Candidate inference | A possible convention inferred from an isolated choice, repetition or outcome | A short candidate note in the relevant existing task if useful. Label uncertainty; do not expand scope or present it as the user's decision. |
| Task authorization or restriction | Permission to push this candidate, a browser restriction, a temporary no-build instruction | The relevant task/checkpoint, with object and scope. Never a standing release permission or global preference. |

An explicit decision can be captured after one occurrence. “Would auto-save reduce mistakes?” is a question. It neither authorizes a change nor replaces the existing save contract. “Use auto-save for this draft editor” sets a scoped direction. A prediction about reduced errors remains unverified. A repeated inference is still an inference. A local correction such as “use the themed selector for this mailbox picker” does not mean “ban native controls everywhere.” A factual `pnpm-lock.yaml` does not mean the user wants pnpm in every repository.

For meaningful decisions record enough to recover the rule: what applies, where it applies, source, status, and replacement/exception relationships when relevant. Reuse a stable existing decision/task ID; do not require a new ADR or full form for a small convention. Avoid copying chat transcripts or sensitive values.

## One home per responsibility

Design adaptation uses the [shared procedure](../../../../.creator/references/design-adaptation.md). Keep the project's existing design owner, language and conditional references. An adopted rule should be usable locally without loading its upstream source; provenance is not a live policy import. Preserve local amendments on subsequent library updates, and allow a justified no-change result.

- **Current state**. Open with the audience, purpose and decisions that shape work. Distinguish what is in users’ hands from local changes, verification gaps and live work. Link to module owners and entry commands. A repository map alone cannot explain product direction.
- **Effective expectations**: accepted product requirements, design principles and release conventions, including requirements not yet implemented.
- **Active work**: still-applicable tasks, dependencies, verification gaps and recovery conditions. A missing file or absent implementation alone does not cancel a requirement.
- **Historical evidence**: prior decisions, implementation, failed/skipped checks, reviews and releases. It explains what happened, not what must be done next.

On startup follow the current entry to the task's owner. In multi-project workspaces check the relevant module and environment. Report what actually needs a decision or next action. Keep completed milestones, release logs and obsolete checklists out of the reading path.

## Applicability is separate from execution

| Applicability | Meaning and action |
| --- | --- |
| Active | The expectation remains valid. An old or unimplemented task can still be active. |
| Superseded | A named successor decision/task replaces this scope. Follow the replacement chain to the current expectation. |
| Partially superseded | Identify exactly which clauses/outcomes are replaced and which remain active; transfer only valid obligations. |
| Retired or withdrawn | An explicit removal/cancellation makes this work inapplicable. Preserve the source and historical results; remove obsolete obligations from the active queue. |

Keep the original implementation, validation, review and release outcomes alongside this applicability. “Retired; browser test was never run” is valid. “Passed” is false if the check never ran. A removed feature's failed review does not become a current blocker unless a still-active dependency or risk is identified.

When a current rule changes:

1. Establish the user's actual decision, scope, reason and exceptions. Search by behavior as well as old names or IDs. Check related acceptance criteria, project design, implementation, tests, module indexes and pending work where relevant.
2. State the current outcome once in its owner and replace competing instructions with a link or remove them. When a rejected approach could return during optimization, keep the reason and an observable acceptance check, not a running list of old proposals.
3. Follow incoming references as well as outgoing links. Retire invalid obligations, preserve partial survivors and identify any implementation or test mismatch. Repair only authorized files. A real gap outside scope remains visible.
4. Preserve historical evidence and link it from the replacement/task when useful. A “retired” label is not a missing test result or a review exception.
5. Check the affected entry and active plan no longer revive obsolete work. Do not re-run obsolete feature tests merely to make the historic Phase look complete.

## Scoped upkeep and cleanup

Ordinary work updates only affected knowledge. An explicit repository documentation cleanup includes legacy documents, module indexes, active plans and historical material in scope. Use the [cleanup guide](../../../../.creator/references/docs-migration-1.5.md) for actual restructuring. Installation, inspection and suggestions alone leave project documents untouched.

A cleanup can change the layout even when every link works. For example, replace competing plans with one set of active outcomes, extract valid work from a mixed old phase, combine its closed evidence with related history, then repair inbound links. Keep stable IDs and failure records. If the existing structure already works, identify the checks and leave it alone.

Before moving or removing material, establish its responsibility, source, replacement and recoverability. Keep unknown or concurrently edited documents. Unreferenced does not mean obsolete. Do not delete unique decisions, evidence or unresolved expectations to reach a size target. Follow the shared batch-queue closure rules and preserve items not covered by the actual review/retirement scope.

## Verification and handoff

Structural checks verify paths, declarations and links; semantic self-review verifies ownership, applicability and replacement relationships. Neither is a fresh model-behavior evaluation. Report these evidence types separately. A `complete` registration is not proof of deployment, user acceptance or every historical test.

Start again at the ordinary entry without consulting the old index or the cleanup notes. Trace one changed decision into an affected task and check a still-live obligation. If the evidence does not establish intent, keep that point unresolved and continue independent work. A self-check is distinct from a fresh reader trial.

## Examples

### Capture an ordinary project correction

The user says, during settings work, “keep the overview concise; edit multi-field settings in a dialog.” Update the existing project design rules with that scope and rationale. Preserve inline controls for explicitly exempted high-frequency options. Do not wait for “remember” and do not impose the rule on another app.

### Preserve a reason across optimization

A user rejects repeated checks during one authorized operation because they interrupt work. Record the scope and observable outcome in this project's contract. Check whether repeated calls are authorization checks, progress reads or writes. Count the affected calls and preserve independent request, revocation and write protections. Never turn this example into a general rule to skip authorization.

### Preserve release differences

Project A uses `vX.Y.Z`, pnpm and a combined bilingual changelog; project B uses `X.Y.Z`, npm and separate language files. A request to reuse B's release approach in A may establish the shared dev-to-main procedure, but the implementation must inspect and preserve A's actual tag, package and resource contracts unless the user changes them. A prior authorized release does not authorize the next one.

### Retired AIWorker must not return as a task

A historical Phase records missing cross-site AIWorker browser tests. A later effective decision removes that shared capability. On “familiarize yourself with the repository,” report the current independent-site architecture and mark the old checks historically unperformed but no longer applicable. Do not schedule tests, restart a reviewer, ask again whether to remove the feature, or claim those tests passed.

### Partial replacement and still-valid work

A replacement removes cross-site authentication but retains per-site AI chat. Close the obsolete cross-site test obligation, retain a still-required chat error-recovery test, and link both decisions. Do not archive the entire Phase as if all its behavior disappeared.

### A withdrawn motion preference updates all current consumers

The user changes a project motion policy. Revise the authoritative principle and any currently effective Design-Brief clause or active acceptance case that still states the old behavior. Retain historical reduced-motion test results as historical evidence. Do not apply this preference to other projects, and do not mark remaining unrelated design issues resolved.

### No automatic cancellation from code

An accepted export feature has no implementation. With no withdrawal or replacement evidence, keep it as an active, unimplemented requirement. An unused document or old timestamp is not a cancellation source.

## References

Use the [shared project knowledge reference](../../../../.creator/references/project-knowledge.md) and relevant sections of the [workflow contract](../../../../.creator/references/workflow-contract.md). For a broader authorized legacy migration, use the [migration guide](../../../../.creator/references/docs-migration-1.5.md).
