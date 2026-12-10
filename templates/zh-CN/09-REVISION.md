# 失败、修订与恢复任务合约
**HAGE-08–09、14–17、20 · L2/L3**
保留失败候选及审查结果；修复根因而不是修饰报告。新候选使旧候选绑定的批准失效，除非其授权明确仍适用。

- task_id: [原合约]
- previous_candidate_id: [失败/部分通过候选]
- review_ref: [缺陷 ID 及真实证据]
- failure_summary: [观察事实与推测原因分开]
- affected_scope: [失败范围；仍有效的部分]
- preserved_baseline: [已知安全版本和未受影响证据]
- hypotheses: [替代解释；最小可判别实验]
- proposed_fix: [目标、不做什么、允许边界]
- authorization_ref: [现有范围或真实新增授权]
- new_revision: [待分配的唯一修订/候选身份]
- gates: [原强制检查 + 针对性回归/负控；只使用已批准的修订标准]
- escalation_stop: [预算、反复无改善、新风险]
- recovery_plan: [回滚/检查点；无授权不做破坏性操作]
- delivery: [证据、结果、保留失败]
- next_action: [重试、审查、停止、缩范围或升级]

不丢弃不利失败结果，不照抄旧 PASS 接受新候选；保留约束并复验受影响门禁。
