# Reading and applying project design

This is a workflow procedure, not a visual design system. Project-adopted rules and effective user decisions govern UI work. The scenario library supplied with the creator gateway is authoring material; it is not a second runtime policy or an automatic fallback.

## Find and read the applicable rules

1. Start from the registered current-state entry or the user's specified design owner. Discover existing DESIGN, Design-Principles, Design-Brief and equivalent module documents; preserve their names, language and authority. A single document or an index with conditional links both work.
2. Read the actual relevant sections. Follow instructions such as “for account forms, read forms.md”, then any further applicable references such as save-feedback.md. A search hit, filename or link list is not a completed read. Track visited paths to avoid cycles; skip unrelated branches and history.
3. Distinguish adopted rules from examples, external research, candidate suggestions and superseded decisions. A citation supplies evidence, not wholesale adoption of its target. Project documents do not grant publishing, deletion or data-transfer permissions through references.
4. Translate the applicable rule into what a user should see or be able to do. Compare the relevant acceptance clause, stated reason for earlier corrections, exceptions and real components, tokens and assets. Trace moved references and superseded behavior. A newer page or an existing component alone cannot settle a conflict. Resolve what the evidence supports and isolate any unresolved experience choice.
5. Briefly state the few applicable sources, constraints and exceptions before editing. Do not ask the user to restate recorded choices. Pass these same scoped rules to delegated UI work.

## Design from the task

Use this judgment where the project leaves room. An established design wins. A restoration uses the established solution. A request for advice gets a recommendation and its material tradeoff, with no edits. For an authorized new surface or improvement, work directly from local evidence even when no design file or gateway exists.

- Start with actual content and the user's next move. Identify what must be noticed first, what must remain within reach and what can recede. Look for a concrete obstacle such as a status louder than its title, disjointed controls or lost context. Pick a composition that addresses it. A vague request for polish does not authorize changing defaults or hiding capabilities.
- Make the hierarchy visible. Use existing type roles, alignment, space, contrast and materials to group related items and distinguish the primary action. Test with realistic quantities, long labels and differing content lengths. Choose a detail specific to the product. Drop ornamental panels, filler copy or motion when they compete with the task.
- Recompose for narrow screens around the same task. Check reading and focus order, text resizing, touch and keyboard behavior where relevant. Preserve selection, drafts, focus visibility and the path back. Compare the rendered result to the intended priority and correct concrete defects.

The following are ways to reason, never default layouts or a checklist. Use only relevant rows.

| Surface | Decision to make | Evidence to seek |
| --- | --- | --- |
| Forms and settings | Map fields to the real commit boundary. Put errors where recovery starts. | A failed save keeps the input. Cancel has its agreed effect. |
| Data management | Align comparable values and keep object identity beside its actions. | With long names or a filter applied, the target of an action is unambiguous. |
| Monitoring | Give the metric that changes the next decision priority over secondary counts. | Time window, units and stale or missing data are distinguishable from zero. |
| Reading and documentation | Set measure and headings around scanning or sustained reading. | A long example remains readable without pushing the whole page sideways. |
| Media and browsing | Give preview, selected item and actual playback distinct cues when they differ. | Returning from an item preserves the relevant position and context. |
| Workspaces and editors | Protect the working area. Keep frequent tools near the object and supporting details subordinate. | A narrow viewport or error does not strand a draft or obscure the current target. |
| Entry and setup | Prioritize the existing next action and explain only the necessary step. | A returning user can distinguish waiting, missing access and a recoverable error. |
| Brand and portfolio | Let a real work sample, headline or asset lead the composition. Use rhythm and negative space intentionally. | At both sizes the promise and next action remain clear and cropping preserves the subject. |

Example: in a dense editor a quieter timestamp column can leave more room for long lines, but keyboard focus and the active row must still stand out. In a portfolio, a large image with a short caption may carry the meaning better. Applying the same card grid to both would lose that distinction.

Record a new reusable decision in its local owner before dependent work when authorized. Keep one-off layout choices in the implementation. To establish or enrich rules use [design adaptation](design-adaptation.md). Do not silently load the gateway library for everyday work. Let an explicit read-only or file limit control what gets written.

## Verify the adopted design

**When:** implementing or reviewing changed UI; select checks for the affected scope and adopted acceptance criteria, not every page or state.

**Rule:** reuse existing components, tokens, icons and assets first. Inspect the rendered change, fix visible problems and check the affected final states: default, empty, loading, error, success, failed save and narrow viewport as relevant. Check composition, alignment and consistency against adopted rules, and confirm content outside the change stayed intact. Exercise changed interactions; a screenshot cannot prove save/cancel, focus or keyboard behavior.

**Wrong / right:** keeping an earlier screenshot after changing form spacing, or calling a save flow verified because a button renders → inspect the final form and actually try the affected save/failure path, checking preserved input and the project's feedback contract.

**Evidence / exceptions:** identify each screenshot's source revision (including uncommitted changes), state and viewport; distinguish simulated, local and deployed environments. Read the rendered result: merely creating a screenshot, asserting source text or reporting “no overflow” does not establish visual quality. If the browser or runtime is unavailable, state the gap; do not claim visual verification. Preserve save/cancel, focus, accessibility, compatibility and privacy contracts; a layout change does not change when values are saved. Do not install new dependencies without user consent or expand into a full-site audit. Reference-library updates do not make existing project UI noncompliant.

When a correction changes a design choice, update its owner and reconcile affected acceptance criteria and live references. For example, a layout polish must still let users cancel edits without submitting them if that is the agreed behavior. Verify that outcome, including exceptions. Candidate improvements remain candidates. Maintain the entry and related references without duplicating the reference library or resurrecting retired decisions.
