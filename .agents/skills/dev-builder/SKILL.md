---
name: dev-builder
description: Implement and verify a defined feature, UI change or maintenance task.
---

# 开发实施

## Purpose

完成最小完整变更，证明可观察行为并留下下一会话所需的当前事实。

## Trigger

目标、预期行为、范围和验收足够明确；可以是产品短任务、Phase 或非诊断型维护。

## Required context

按任务选择现状、有效需求/设计、相关任务、工作区修改、验证入口和授权。已有有效上下文可复用。

涉及 UI 时按[项目设计](../../../.creator/references/project-design.md)读取已采纳规范及适用的逐层引用、组件、素材与例外。即使直接要求“把这个页面做好用”也应结合实际内容改进层级和操作，缺规范时在本地解决必要缺口，不等网关。已有规则明确时直接遵循。

## Workflow

1. 确认路线、规模和具体影响。符合 Phase 条件却缺计划时先补计划，其余短任务直接执行。
2. 核对有效决定、用户纠正的原因、代码与他人修改。实现满足约束的最简完整方案。新增重复检查、兜底或兼容层要有具体失效场景。撤销能力按[删除规则](../../../.creator/references/workflow-contract.md#removing-a-capability)核实实际依赖。
3. 用针对性行为检查验证；必要构建/测试通过后，有新变更、失败或疑点才重复。
4. 验证后更新受影响现状、需求状态、设计和计划；无影响的入口不机械刷新。
5. 按任务可分离性与收益选择有边界的子代理。R2 使用 fresh reviewer，尊重用户和宿主限制。R0/R1 不自动审查。已验证的小修可直接交付，实际需要延后复查时才入队。
6. 聚焦处理审查发现，有实质修复可再复核，无进展或资源预算用尽时保存恢复检查点。
7. 在安全收尾点用 project-knowledge 对账已改变的决定、实际状态与仍适用的任务。无实质变化不新增记录。完成整个授权目标和必要集成后交接。

## Output

实现结果、相关契约与文件、验证结果及适用基线、更新的文档、按需拆分的实施/验证/审查/发布状态和下一步。

## Stop or escalate

未知正确行为影响方案时只暂停相关部分。不能以验证缺口代替完成，也不能因为工具失败或多个文件就自动升 R2。外部动作按已有明确授权边界执行。

## References

涉及集成、交付状态或审查时读[阶段契约](references/stage-contract.md)。文档、队列及审查细则按需查[共同契约](../../../.creator/references/workflow-contract.md)。

验证修复或需要判断检查是否有效时读[验证方法](../../../.creator/references/verification.md)；实现或验证 UI 变更时读[项目 UI 实现与验证](../../../.creator/references/project-design.md#verify-the-adopted-design)。
