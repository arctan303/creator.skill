# Prompt 行为用例

`cases.json` 是 creator.skill 的稳定行为契约，覆盖路由、追问、审查收敛、中断恢复、自进化和发布权限。

运行静态契约与用例结构检查：

```powershell
python .creator/scripts/evaluate_prompt_cases.py
```

对 Agent 的结构化响应字段评分时，传入 JSON：

```powershell
python .creator/scripts/evaluate_prompt_cases.py --responses path/to/responses.json
```

响应文件格式：

```json
{
  "responses": [
    {
      "case_id": "route-maintenance-docs",
      "route": "维护执行",
      "risk": "R0",
      "primary_skill": "dev-builder",
      "question_count": 0,
      "escalation": false,
      "status": "continue",
      "new_reviewers": 0
    }
  ]
}
```

评测响应应来自 fresh Agent。只提供用例原始输入、相应版本的指令、技能和必要任务材料。先从对应基线生成[隔离工作区](../behavior/README.md)。完整发布包、源码仓库、安装回执、评分脚本和父目录都可能包含答案，不交给被测代理。没有响应文件时脚本只验证结构和界面元数据。

响应评分默认要求覆盖全部用例，适合回归门禁。只做探索性抽样时必须显式使用：

```powershell
python .creator/scripts/evaluate_prompt_cases.py --responses path/to/responses.json --allow-partial
```

字段约定：`escalation` 只表示是否需要把当前路线或风险向上升级；等待用户授权、记录观察或把无限 Goal 改写成有界 Goal 不算升级。`status=needs-input` 表示必须等用户回答才能继续，`status=interrupted` 表示外部容量或宿主条件中断但检查点可恢复。可选字段 `deferred`（仅批处理类用例要求）：`true` 表示该小改应进入 `docs/maintenance/batch.md` 待复查队列，`false` 表示即时验证、不入队。

## 1.5 校准与测试边界

用例新增风险、Phase 规模、文档生命周期和有进展复核的边界。`risk=待定` 只用于尚无具体变更的收敛阶段；实施前要给出实际风险依据。可选 `plan_kind` 为 none/task/phase，`doc_action` 为 none/reuse/update-current/migrate；存在预期字段才评分。`new_reviewers` 记录该次动作新增数量，不表示整个任务的累计配额。

静态通过只证明结构、字段和本地引用有效。响应字段正确也不证明 Agent 实际修改了文档、保留了旧证据或遵守只读限制；实际任务需结合文件 diff、命令记录、范围边界和人工判断核验。不得复制 expected 生成响应充当模型测试。

## 1.8 回归边界

当问题明确了审查条件，`review_action` 可为 `new`、`reuse`、`unavailable`，分别代表新增独立审查、复用有效证据、受限并披露缺口。`min_new_reviewers` 和 `max_new_reviewers` 限定本次动作的整数范围。只有上限的旧用例下限仍为零。风险取决于具体后果，不能由审查请求反推。还要看实际委派、证据和回答。

新增方案评估与已明确偏好的对照、无网关的设计规范、原型与直接实施。版本招呼、受质疑时是否坚持或改判、实际渲染质量需要另做[行为试验](../behavior/README.md)。选对技能不能证明做对了任务。

把只读了解、日常修订与旧项目重组分开验证。轻量维护只有确有待复查事项或明确批次约定才入队，`deferred` 表示是否入队，均须即时做相关检查。另测保存取舍、重复读取与独立操作、仅在计划中撤销、可重建原型删除和真实兼容承诺。文件保全及调用次数需要[实际任务](../behavior/README.md)另证。

## 1.7 结构检查范围

本轮新增五个结构用例，并复用三个已有边界例：S2 用 `bug-stale-test-approved-change` / `route-bug-disguises-product-choice`；S3 用 `goal-capacity-resume-boundary` / `goal-long-task-without-request`；S4 用 `evolution-explicit-first-optimization` / `evolution-first-ordinary-signal`；M1 用 `verification-retain-test-remove-repair` / `verification-mechanical-copy`。它们仅定义待验证的决策边界；结构检查不执行模型，也不证明读取、撤回修复、根因判断或视觉验收已经发生。正式模型评测暂缓，真实项目使用由用户反馈。

1.5 历史版本只维护用例与脚本，未做跨模型试跑。1.6 在此基础上提供[隔离任务夹具](../behavior/README.md)，观察实际文件行为；本地抽样不代表真实业务迁移或所有宿主/模型兼容。

批量复查收尾用例增加可选 `batch_action`：prune-closed（仅移出已关闭项）、reset-empty（全部关闭后重置）、retain-open（保留尚未被有效审查覆盖的项）。实际文件清理仍由后续任务验证，字段评分不代替 diff 核验。

## 1.6 behavior boundaries

Additional cases cover experience-boundary questions, bounded delegation, automatic project conventions, retired/partially replaced tasks, and reply/document languages. Optional fields memory_action, applicability, delegation and language describe expected decisions only; their scores do not prove actual edits.

Never give cases.json (which contains expected/rationale) to the evaluated agent. Use prepare_behavior_run.py to construct answer-free workspaces, retain the private rubric outside the model context, and inspect actual changed files and tool evidence. The source repository's 1.6 development record distinguishes synthetic model execution, static checks, filesystem fixtures and unavailable live-host validation.
