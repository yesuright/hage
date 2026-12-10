# 发布决策及执行记录
**HAGE-01–04、12、14–17 · L1–L3**
任何发布前先完成预检。接受候选不自动产生对外发布权限。L3 保留明确的候选绑定授权；L1 例行低风险操作可引用有效条件预授权。

## 预检
- task_id: [合约]
- candidate_id: [准确版本或摘要]
- baseline: [现行正式状态]
- candidate_identity_check: [实际匹配、方法、时间]
- applicable_mandatory_gates: [至少一项；所有 ID/结果/证据]
- acceptance_ref: [决策、候选、是否必需、精确范围]
- authorization: [真实授权者、明确记录或预授权、候选/范围、目标、条件、有效期及撤回检查]
- release_target: [环境、分支、目的地]
- rollback_or_mitigation: [方案或不适用理由；L3 必需]
- privacy_license_check: [材料获准、无受限数据]
- preflight_result: [符合条件 / 不符合]
- release_status: [CANDIDATE/AUTHORIZED]

任一强制指标失败、部分通过、阻塞、未测，或缺少授权/必要验收，不得发布。候选或环境漂移时重新核对。若允许范围调整，创建经实际批准的修订合约并审查；不可重标旧证据。

## 实际发布（仅在符合条件并获准后）
- actual_operation: [命令、执行者、时间、目标]
- verification: [真实读回/Commit/版本/结果；限制]
- released_candidate_id: [已核实身份]
- release_status: [实际验证后才标 RELEASED；否则报告失败或不确定，保留先前已核实的正式记录，并标明实际现场偏差]
- state_update_ref: [已更新入口 / 未同步原因]
- supersedes: [上一版，如适用]
- next_action: [观察/回滚/停止或下一授权任务]
