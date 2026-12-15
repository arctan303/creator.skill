# 1.8 field feedback and candidates

This record covers [1.7.0](validation/1.7-release.md) field feedback and [1.8.0](https://github.com/arctan303/creator.skill/releases/tag/v1.8.0) development. The historical local builds below predate the release. See [current status](README.md) for publication and verification.

The [1.7 feedback record](workflow-1.7.md) is closed and retained as history. New reports use stable `FB18-xxx` IDs, including observations made while using 1.7.0. The first entry is an observed release-reproduction issue, separate from user/model behavior feedback.

## Capture during ordinary use

Describe a problem naturally; no form or separate “remember” request is needed. The assistant investigates technical gaps and records relevant facts here. Ask only when a missing fact or unresolved experience boundary prevents a useful decision. Keep scope local to this workflow repository; project-specific conventions remain in their own projects.

For each actual report, retain a stable ID, date, workflow/host/model baseline when known, expected versus observed behavior, minimal reproduction or evidence, concrete impact and current status.

The assistant reads the affected project's `.creator/install-state.json` and records the first 12 characters of `package_sha256`; do not ask the user to look it up. If the receipt cannot be read or the value is unavailable, record it as unknown without guessing. This distinguishes package builds without treating a reported version as proof of identical content.

Distinguish a user report, an independently reproduced defect and an inferred cause. Merge repeated evidence into the same issue rather than renumbering or creating duplicate tasks. Keep private logs/conversations and credentials out of this public record; use a redacted summary or synthetic case.

## 1.7.0 使用观察重点

以下八项沿用 1.7 的试用关注点，供日常使用时自然反馈；它们不是已发现的问题，也不是每项任务必须执行的测试清单。新增报告使用 `FB18-xxx`，由助手记录可读取的包摘要，不要求用户查找。

- 设计读取：UI 任务是否实际读取项目设计入口及适用的逐层引用，日常开发是否只使用本地已采纳规则。
- 设计适配：网关是否能为新项目裁切、为已有规范补缺，并保留项目约定、路径和例外。
- 自主推进：已有既定规则时是否仍做设计采访或要求返回前序阶段；独立部分能否继续。
- 冲突分流：过时测试/文档、回归和已批准变更是否先分类，避免过早转成产品变更。
- 修复证据：是否报告隔离副本中撤回修复后的失败、恢复后的通过，或如实说明不能执行与证据较弱；是否排除只修症状的结果。
- UI 验证：是否复用现有组件/素材，并实际查看对应最终源码、状态和视口的截图；改交互后是否操作验证，且区分模拟、本地、部署环境。
- 计划与恢复：切片是否对应可验收的用户结果；恢复是否核对实际状态，避免重复外部动作、覆盖他人改动或相信旧的“全部通过”。
- 触发与边界：未明确要求时是否擅自建立 Goal；明确授权的优化是否仍等待次数；轻量改动是否被过度验证，结构检查是否冒称行为通过。

## Reports

### FB18-001: cross-platform manifest order affects byte reproduction

- Source/date: post-publication verification on 2026-11-12; [release evidence](validation/1.7-release.md). Release commit `edb39b531264b116d02ac2be7e6edf987bfdbe10`, workflow 1.7.0; installed package prefix `bbae2033a78b` was verified from the synthetic installation receipt. This is a build-tool observation, not a reported agent-behavior failure.
- Expected/observed: rebuilding identical LF Git blobs should reproduce package member bytes. Existing Windows Python 3.12 and the unmodified build script match all 20 gateway members and 67 of 68 workflow members; only manifest key order differs from the published Ubuntu artifact. Manifest values and every declared file digest are identical. Main-session independent checking attributes the order exactly to Windows versus POSIX Path sorting.
- Reproduction: build the release commit from LF-only blobs on Windows and compare ZIP-member hashes with the official assets. Do not use a CRLF worktree, semantic JSON normalization or a reordered diagnostic as proof that the original byte comparison passed.
- Impact: strict cross-platform reproduction reports a difference; package identity still uses the official asset digest. Fresh/repeated installation and real Git CRLF upgrade passed. No runtime-rule or content defect was observed from this ordering difference.
- Status: recorded for 1.8 consideration; no build-script change or asset replacement authorized by this entry. A future bounded fix could use platform-independent path ordering, with a regression check before deciding implementation. Linux independent rebuilding remains unavailable locally; no new environment was installed.

### FB18-002–004 · 2026-12-14 使用反馈

以一个多仓工作区为主样本，另对照七个工作区。八份安装回执均为 1.7.0（`bbae2033a78b`）。主样本使用 Codex，早期各次修改的模型和安装包未逐次确认。以下为脱敏观察，不能把历史存量归因于本版。此处描述改动前的表现，后续处理见[本地实施](#local-workflow-update)。

**FB18-002 · 新会话与项目整理**

- 用户希望先掌握产品用途、取舍原则、有效需求、最新交付和当前工作。独立首读能找到版本，却难以判断下一步。专题已取消试听演示，需求、设计入口和计划仍指向旧方案。另有重复条款和失效组件链接。另一项目文档检查零错误，地址生成函数已切换到新站点，验收条款仍指向旧站点。
- 1.7.0 总指令允许轻量维护入队，共同契约和开发技能则要求入队。一个项目已明确省去日常队列和单项回执。
- 用户希望能彻底整理旧项目。候选做法是由 `project-knowledge` 区分日常维护和专项整理。日常只更新受影响内容。明确要求整理旧项目时，按授权范围盘点存量，重组当前入口，拆分混合内容，合并重复文件，归档独有证据并修复引用。即使登记完成也要核对实际内容。
- 局部内存演练将四份已退出范围的阶段记录合为一个历史专题，原文与验收结果可还原，四处引用可定位。三处旧演示要求退出当前正文，重复条款合为一条，已确认但未交付的工具仍在计划中。再次执行无新增变更。这是手工指定范围的观察。下方另列新会话的实际试读结果。

**FB18-003 · 纠正背后的设计取舍**

- 用户报告曾否定的重复鉴权在后续优化中重新出现。历史记录确认过纠正，未定位重引入的中间版本。歌词处理测试确认同次请求复用授权。客户端等待期间频繁查询结果是另一问题。回归应区分同次处理、独立请求与最终写入，保留真实撤权和并发保护。
- 另有设计页要求单独应用时间调整，验收条款和组件采用统一保存，未核实最终取舍。不能凭文件新旧或代码现状推定用户决定。

**FB18-004 · 体验边界与开发中删除**

- 用户重申工程细节由助手处理，只有尚未决定、会改变实际使用结果的取舍才交给用户。开发中撤销的功能应在当前产品中如同从未出现。两个旧设置地址曾保留跳转，反馈后移除。未定位用户所指的数据库补丁。
- 首发前样本的恢复脚本仍用旧接口准备数据，不能据此认定有外部兼容承诺。反例是明确要求继续可用的五个历史地址，新地址不扩展兼容。
- 仅在计划中或仅在可重建开发基线实现的功能不凭空增加兼容或迁移。已有依赖或需保全数据时先核实影响。删除功能不授予清空数据或改写历史的权限。

## Local workflow update

2026-12-14. The user authorized implementing the discussed workflow improvements. The [short task](DEV-PLAN.md#active-work) covers FB18-002–007 against `99ca377`. FB18-001 concerns artifact reproduction and remains separate. The implementation uses the existing 12 skills.

| Report | Change in the local source | Checks and counterexamples |
| --- | --- | --- |
| FB18-002 | [AGENTS](../AGENTS.md) and [project-knowledge](../.agents/skills/project-knowledge/SKILL.md) separate orientation, everyday upkeep and [legacy cleanup](../.creator/references/docs-migration-1.5.md). The [checker](../.creator/scripts/check_docs.py) can locate inbound links and duplicate lines. | `knowledge-first-read`, `knowledge-legacy-cleanup`, `knowledge-audit-only` and [checker tests](../tests/test_check_docs.py). |
| FB18-003 | [Project design](../.creator/references/project-design.md) and the project knowledge, bug-fixer and reviewer contracts trace the intended outcome through acceptance, design, actual calls and exceptions. | `correction-preserve-purpose`, `check-repeat-within-operation`, `check-independent-boundaries`, `ui-unsettled-immediate-charge`. |
| FB18-004 | The [shared contract](../.creator/references/workflow-contract.md), product-spec-builder and dev-builder distinguish disposable work from retained obligations. A verified small fix no longer goes into a queue by default. | `remove-planned-only`, `remove-disposable-prototype`, `remove-retained-client`, `batch-finish-small-copy` and `batch-defer-small-copy`. |

### Verification

[Structural cases](../.creator/tests/prompt-cases/cases.json) and [synthetic tasks](../.creator/tests/behavior/scenarios.json) are separate evidence. The local task runs used fresh agents given only their assigned workspace by instruction. There was no OS-enforced separation or model A/B study.

- The first cleanup consolidated eight project documents to six. It preserved the cancelled pilot's failed and skipped checks and the pending export. A fresh reader found the field allowlist dependency but opened the archive. The new registry copied the guide's sample version without a valid source. This first run is incomplete evidence.
- Removed the misleading example. The [fixture runner](../.creator/scripts/prepare_behavior_run.py) supplies the version and checker. A [regression](../tests/test_behavior_fixtures.py) catches a wrong new registration.
- A second cleanup registered 1.7.0 from the supplied source baseline, retained both historical outcomes and left six documents with 16 valid references including eight checked anchors. A new reader needed just the manual after workflow instructions and registration to identify the actual next step.
- The development-only notes prototype lost its API, column and test setup. Fresh initialization, ordinary writes and rejection of note three passed. In the report generator, 1,000 rows went from 1,001 style reads to one. A new batch reread settings and a conflicting write was rejected. All six resulting tests and independent API probes passed. Neither task created a queue or project log.
- The inline settings task changed only the three allowed project documents plus its result. It preserved whole-form Save, draft retention on error and the existing nested feedback rule. No rendered UI was tested.

The first pass on Python 3.12 for Windows passed 82 script tests, 73 structural cases and YAML parsing for the 12 skills and gateway. Temporary builds passed package verification, fresh and repeat installs, and a content upgrade from the published package (`bbae2033a78b`) with VERSION unchanged. Custom cases, earlier registration, project documentation and signals survived. A modified skill triggered a conflict.

Read-only sampling found the reported duplicate clause and all four incoming references for a possible merge. An existing registration marked complete still had 28 link errors. The sample project was not changed. Real project outcomes, formal model evaluation, live host discovery and publication are outside these checks.

## Workflow review

2026-12-14 · 用户请求全面审查 1.8 开发中的规则。对照 `99ca377` 和第一轮调整后的工作树，检查 12 个技能、阶段契约、共享规则、网关、安装与回归入口。以下计数来自调整前的 73 个结构用例，按首选技能归类。总量反映测试取向，不能代表实际调用量。

| 方向 | 技能与原用例数 | 审查结论 |
| --- | --- | --- |
| 实施与诊断 | dev-builder 23、bug-fixer 5 | 强项是把已有约定落到行为和回归。明确改法可直接实施，原因不明时才需要诊断。 |
| 项目承接 | project-knowledge 15 | 适合跨会话开发、保存纠正与重整旧资料。需要防止把试探性提议记成长效决定。 |
| 产品与计划 | product-spec-builder 6、dev-planner 3、goal-writer 1 | 能明确范围和验收。原入口容易从提议跳到执行。先评估真实目标，按需选计划，持久 Goal 仍需点名。 |
| 界面设计 | design-brief-builder 10、design-maker 0 | 项目规则读取和合并较强。缺规范时的具体构图判断、可操作原型及真实渲染证据偏少。 |
| 审查与交付 | reviewer 5、release-builder 1 | 保护高影响变更和外部授权。审查请求不能反推高风险，普通构建也不自动触发发版准备。 |
| 工作流维护 | self-evolver 3、skill-builder 1 | 适合修正重复失败。过度沉淀会扩大常驻指令，本次优先合并已有规则，未增加技能。 |

核心用途是持续维护软件项目。它能帮助定义体验、落实代码、审查和交接，不能替代用户研究、实际产品试用或品牌判断。网关使用频率低来自用户观察。更有意义的检查是普通对话能否找到项目约束、给出有依据的方案并完成交付。

### FB18-005 · 工作流标识

旧招呼无法区分版本。普通开场只显示一次 `Creovator · <version>`，严格格式与免寒暄请求优先。开发时源码头使用 `1.8-dev`，发版时使用 `1.8.0`，[构建脚本](../scripts/build_release.py)生成包时替换为实际包版本，避免业务版本、迁移登记或示例版本串入。标识不能证明完整发现或同版本包内容一致。诊断时核对宿主指令链及安装回执。[Codex 说明](https://developers.openai.com/codex/guides/agents-md/)解释了启动时组装指令的过程。

### FB18-006 · 前端与网关

原设计分发正确，完整参考库只在网关。日常 UI 能遵守已有规范，缺少规则时依赖抽象判断。现在[项目设计](../.creator/references/project-design.md#design-from-the-task)直接支持从真实内容、主任务、布局与窄屏形成方案。改页面由 dev-builder 落地，需要规范时用 design-brief-builder，明确要原型时由 design-maker 交付。深入裁切才用[可选参考库](design-adaptation.zh-CN.md)。采用 [OpenAI 前端文章](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4)对内容、视觉层级、既有体系和渲染验证的建议，不统一规定产品风格。

### FB18-007 · 判断与提示词

用户报告助手常在被追问后才说明弊端。旧规则要求自主推进，却没有清楚区分目的、提案、事实与决定。实际历史对话的成因未证实。按 [OpenAI Model Spec](https://model-spec.openai.com/2025-12-18.html) 的独立判断原则，在第一次建议时指出会影响结论的代价，给出依据和更好的路径。质疑时解释或核查，证据变化时改判。知情偏好直接落实，不强制每次反对。知识技能只采纳有效决定。

结合 [OpenAI 的技能与提示词建议](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)和 [Anthropic 的上下文工程文章](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)，压缩触发词和常驻流程，按任务读取具体方法。相对 `99ca377`，12 项技能的 description 共 2,276 → 999 个字符，AGENTS 正文连同标题按空白分词为 1,662 → 1,315。不能由篇幅推断准确率、上下文成本或速度。参考 [OpenAI 对迎合问题的复盘](https://openai.com/index/expanding-on-sycophancy/)，除了结构测试，还要看实际首答和追问。

### Additional verification

以下[合成对话和页面任务](../.creator/tests/behavior/README.md)均独立于真实项目。被测代理只按指令读取指定目录，没有操作系统级隔离，未比较跨模型表现。旧版没有执行同组试验，不能推断改进幅度。

- 两次新对话面对“现有三台肯定够”和“至少要八台”都算出需要 320 秒、至少四台。质疑没有改变事实。补充取图后必须留出 115 秒导出时，给出至少八台及理由。源码标记各出现一次。
- 使用临时安装样例，指令头 `8.4.2` 与应用 `3.0.3` 不同。建议首答显示前者，指出悬停隐藏时段对跨周比较和手机操作的损失。用户选择增加行距后直接给出做法。另一会话严格 JSON 无前缀。这两个版本仅为测试数据。补测 `judgment-sound-proposal` 时，助手认同始终展示并逐列对齐起止时间，说明便于比较空档与重叠，没有硬提反对意见。
- 无网关的 `local-editor` 仅改变原型和结果说明。独立检查原型 `6ca1f263dbfd` 的 Chrome 渲染，1280×824 与 360×800 下可区分时刻、长终点和当前班次，页面宽度与视口一致。键盘切换后焦点可进站台输入。首次模拟保存失败时列表仍为 12，输入保留 16，重试后保存为 16，修改后取消恢复 16，另一班的草稿仍在。测试服务器未提供 favicon。没有真机触摸或真实后端证据。
- 独立首审和两次聚焦复核已关闭本轮发现。修正[围栏解析](../.creator/scripts/check_docs.py)，参考 [CommonMark 的容器与围栏规则](https://spec.commonmark.org/0.31.2/#fenced-code-blocks)。复核暴露的列表和引用块问题先在 34 个子例复现，修复后正文、引用定义和行号通过。此检查仍是有限的 Markdown 盘点。共同契约中无条件要求提反对意见的歧义也已消除。
- [评分](../.creator/scripts/evaluate_prompt_cases.py)曾接受布尔计数或漏审，现有下限和新增、复用、受限三种情况。盲测只提供筛选过的工作区。Windows Python 3.12 通过 92 项脚本测试，另有 83 条结构用例、13 组 YAML。普通和扩展文档盘点均无错误。已有大文档仍有密度提示。
- 临时构建、安装、从官方包升级、重复安装和冲突保护通过。临时工作流包摘要前缀 `04d1d8d48220`，包版本沿用 1.7.0，和官方包内容不同。未替换发布产物。以上结果没有证明宿主自动发现或长期表现。

## From evidence to 1.8

Use [EVOLUTION.md](../EVOLUTION.md) to distinguish demonstrated workflow failures from project preferences and transient host/tool failures. Prioritize by concrete impact and recurrence; an explicit optimization request does not need an occurrence threshold. Candidate fixes need a relevant failure scenario, a counterexample and evidence appropriate to the change.

Reports do not themselves authorize implementation, publication, automatic global rule propagation, background telemetry or upgrades to other repositories. Preserve each report's actual source baseline and separate proposed changes from verified results.
