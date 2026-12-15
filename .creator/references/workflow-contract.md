# 共同工作契约

本文件是阶段技能共用的细则，按任务阅读相关章节；路线、分级和授权以项目系统指令为准，不从历史版本重载旧规则。

## 当前知识与决策

- 从登记入口或已有总览了解项目为谁解决什么问题、哪些取舍左右本次任务、各环境实际交付和当前工作。入口只概括有用的事实，按需链接有效需求、设计准则和计划。没有证据的优先级保持未知。了解项目默认只读。
- 需求和验收说明有效预期，现状说明实际结果，计划承接仍需完成的工作，历史解释当时选择。保留已确认但未实现的需求。暂缓项给出适用范围或重审条件。代码、旧测试、最新日期和登记完成都不能单独决定需求有效性。

### Project knowledge and current state

Use [project-knowledge](project-knowledge.md) at a meaningful change, correction or handoff. Keep each rule in one existing owner. For a user correction, preserve the intended result, scope, stated rationale and exceptions with a concise source. Reuse decision IDs where available. Keep inferences as candidates, one-off permissions local and private transcripts out of project memory.

Follow affected consumers in both directions. Update live requirements and acceptance clauses, design references, open tasks and any authorized implementation or tests that still assume the old behavior. Link to the owner instead of copying its rule. Leave unique history intact and outside ordinary startup. Separate **applicability** (active, superseded, withdrawn) from what was implemented, verified, reviewed or released. Close only the invalid parts of mixed tasks. Never count cancelled checks as passes.

### Removing a capability

First establish the authorized scope and what actually depends on it. A docs-only task retires obsolete instructions without changing the product. For an approved product removal, aim for the current experience and maintained baseline to look as if the feature had never existed.

- **Only planned.** Remove the requirement and affected design, tasks and acceptance obligations. No runtime changes are needed for an idea that never shipped or existed in code.
- **Development only, demonstrably disposable.** Remove its code, UI, routes, configuration, fixtures and dead tests together. When no applied or shared history must survive, simplify the initial schema and verify a fresh setup. Do not invent redirects, compatibility branches, fallbacks or corrective migrations. A test helper can be moved to a live path while retaining the behavior it checks.
- **Actual consumers, retained data or supported upgrades.** Trace contract, deployment and recovery evidence. Preserve only the obligations that still apply. Test the affected upgrade, retention or integration path. A first release label alone says nothing about disposable data. Never rewrite applied migrations, reset data or erase history by implication.

Verify absence from the normal path and operation of retained features. If evidence is missing, investigate it. Pause only the affected action for an unresolved consequence or authorization.

### Adaptive execution and experience boundary

When asked to evaluate an idea, test the premise against the desired outcome before accepting it as work. If the evidence reveals a material downside, explain it on the first recommendation and offer a concrete alternative when possible. When the proposal meets the goal, say why it works. Do not manufacture an objection. A proposed mechanism, a skeptical follow-up or a one-off preference does not amend a standing requirement. Follow an explicit informed decision within scope. Keep its rationale distinct from any unverified prediction.

Select the least process that proves the requested result. Solve engineering choices within established constraints. Ask only about an unresolved user outcome, meaningful cost, privacy or scope tradeoff, or missing permission. Explain the consequence and continue independent work. Respect previous decisions.

Before adding repeated checks, retries, compatibility or extra requests, identify the distinct failure or obligation each handles. Reuse a valid result only within its proven scope. Test the common path and the event that invalidates reuse. For example, count calls within one operation, then exercise a changed identity, revocation or conflicting write where relevant. Keep independent trust boundaries and protections intact.

Delegate by separability and value. Determine independent review by actual risk or an explicit review request. Follow the user's language and each document's existing language. Keep canonical instruction paths stable.

## 计划与承接

- Phase 适用于用户点名或多个有依赖、分别验收的阶段；其余使用短任务。路由到计划技能也可以输出短任务，不为凑 Phase 拆碎工作。
- 已有相关活跃任务优先更新。Phase ID 稳定，文件搬迁不重编号；未开始阶段可调整，不受“历史只读”保护。
- 计划索引只保留当前/必要后续阶段和历史导航；不要在索引复制每条验收与命令。
- 阶段至少包含以下信息（可以使用项目等价格式）：

```markdown
# Phase <稳定 ID>：<能力>
目标与范围/非目标：
依据：需求/变更 ID 或用户确认来源
depends_on：前置 ID + 本阶段实际需要的成果；没有则明确无
supersedes：有替代关系时列旧 ID 与原因
任务与预期产物：
验收与验证：
风险及具体影响：
状态与证据：
当前适用性：active / superseded / withdrawn；变化时说明范围和决定来源
```

- 前置阶段标完成不保证所需成果今天仍有效，开工核对相关接口/文件。后继关系从 depends_on 派生，不维护两套关系表。
- 缺失历史只记未知和可证实的当前基线；不能编造 Phase、REQ/AC、审查或测试结果。后续以新的有效任务承接。

## 状态、证据与审查

复杂任务按需拆开：实施（未开始/进行中/完成）、验证（待验证/通过/失败/缺口）、审查（不适用/待审/通过/问题待处理/例外）、发布（未发布/已发布/未核验）。整体可以“本地完成，审查待补”，不一律标已阻塞。

证据说明命令、结果、对应验收和适用代码/环境；运行证据与结构检查分别说明。相关内容改变后只失效受影响证据；不能沿用基于旧文件的审查结论证明新文件，也不能把他人并行修改纳入自己的已验证范围。

恢复执行时，用实际工作区和外部状态核对旧交接，分清工作未完成、等待外部结果和初始化失败。例如上传已成功而回执待取，应核对并续取结果，不重复上传；保留他人的改动。以当前相关代码和环境的证据为准，旧“全部通过”记录不替代核验；无法核对的状态保留未知，不猜测完成或重试外部动作。

reviewer 收到有效契约、风险理由、相关变更基线、验证证据、已知问题和授权边界；不得只收到实现者自评。首审汇总可执行发现，聚焦复核原问题与相邻回归；严重的新问题也需报告，但不自动扩展成全仓审计。

每次复核记录关闭/剩余问题和新增证据。默认在首审后的第 2 次聚焦复核结束时做一次进展检查：有具体剩余风险、可执行修复且继续推进仍在授权/资源范围内，则继续；连续两轮无实质进展或达到用户预算则暂停并写恢复入口。这是进展检查，不是“两轮后永久禁止审查”。

用户接受的例外必须保留具体门禁、风险、授权来源和适用变更，不转成审查通过或普遍豁免。只阻止真正依赖未解决条件的任务。

## 轻量维护队列

- 一次能闭环的 R0/R1 维护，做针对性验证并在回复说明。无需为此新建任务、回执或队列条目。改变后续判断的事实或原则直接更新原文，跨会话工作复用现有任务。
- 只有用户或项目约定要求批量复查，或确有待复查事项时，才把已验证的轻量维护记入 `docs/maintenance/batch.md`。按 ID 原位更新范围、结果、证据链接和待处理事项。队列只保留当前批次。产品变更更新需求和必要任务。R2 和未完成的验证不得移交队列代办。
- 不自动逐项审查。用户要求批量审查或已授权发布/合并准备时，记录本次覆盖的条目 ID、相关 diff 和证据基线，按全局审查规则执行。
- 收到审查结果后，主会话在本次收尾中移出已通过且证据仍适用的条目；未解决、未覆盖、审查中断或有条件通过但条件未落实的项继续留队。有效授权例外可以按其范围关闭，但记录为例外，不写成通过。reviewer 负责给结论，主会话负责更新队列。
- 移出前复用已有审查/发布记录保留批次 ID、覆盖条目、结论和证据链接；无适用记录时只建一份 `docs/maintenance/reviews/<batch-id>.md` 批次回执。唯一的任务或验证明细先完整迁存，不为每条小改建档、不重复复制已有证据。
- 部分通过只清理对应项；清理前重读队列，审查开始后新增或实质修改的项不算已审，保留给后续复核。不能整文件覆盖或顺手删除其他任务的条目。
- 全部关闭后重置原文件，只留标题、“当前无待复查项”和最近一次回执链接；不保留已复查表、旧批次清单或累计统计。下一批复用文件路径但使用新的批次/条目 ID，不复用旧 ID。再次清理空队列不新建回执、不刷新记录。

## 维护责任与增长控制

| 环节 | 同次更新 |
| --- | --- |
| 需求确认 | 当前条款、决定替代关系、待实现标记 |
| 设计变化 | 当前设计规则及受影响引用，不把审美材料扩大为功能需求 |
| 规划 | 相关范围对账、依赖、活跃任务，不重抄历史 |
| 开发/修复 | 验证后更新受影响能力、模块/命令/限制及任务状态 |
| 能力撤销/替代 | 更新现状和有效条款，关闭失效任务/测试义务，历史补撤销来源；部分替代保留有效部分 |
| 审查 | 检查上述相关文档是否同步、旧决定是否失效、证据是否仍适用 |
| 发布 | 对应版本/环境和真实回读证据；不凭构建推断生产状态 |

没有影响现状摘要的小改无需改入口。不要每轮写流水账；阶段完成、决定替代、归档和实质变化时整理。

普通任务只维护受影响知识。明确授权的旧项目整理可按[整理手册](docs-migration-1.5.md)重组全部相关资料，含未登记或登记完成的项目。普通修订不自动扩展成全仓迁移。旧、未引用或超出大小建议都不是删除依据。

现状入口建议约 150 行或 8 KiB 内便于扫读，详细主题约 300 行或 20 KiB 时检查拆分必要性；任一超过只是整理提示，不自动失败。也检查重复内容、长表格和 token 负担。不能压成超长行规避，更不能删除证据凑预算。

内容变大时按模块/职责下沉，入口留短摘要与链接；复杂 Phase 将多轮证据分到关联文件；历史按里程碑归档，历史索引也可分层。保留完整任务与验证，不让所有历史重新进入默认上下文。

## 旧项目

旧路径映射及迁移进度放在 `.creator/docs-state.json`；文件缺失表示未登记，不代表没有好文档。按[迁移手册](docs-migration-1.5.md)适配已授权范围。工作流版本、文档 schema 和本次迁移状态是不同概念。
