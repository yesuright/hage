# L1 — 单记录任务及验收
**HAGE-01–17、22 · L1 配置**
复制到 issue、PR 或对话记录。执行前填写意图、范围、授权及至少一项检查范围内结果与权限的强制门禁；其余按实际结果补齐。新增风险时升级。自查不能称为独立审查。

## 开工前
- task_id: [唯一标识或 issue 地址]
- intent: [期望结果]
- scope: [允许变更、保护对象及禁止事项]
- baseline: [Commit/文件版本或实际初始状态]
- profile: L1; rationale: [影响低、可逆的理由]
- authorization: [真实授权来源、允许操作、边界；条件发布授权或无]
- constraints: [环境、隐私、资源、升级条件]
- gates: [G1 强制：覆盖预期结果和变更范围的标准；验证方式；必要时增加]
- acceptance_required: [是/否；如需要，指定验收者]
- release_target: [目标或无]

## 完成工作后
- candidate_id: [实际 Commit/哈希或唯一产物标识]
- changes: [实际变更、非预期副作用]
- evidence_refs: [实际命令/结果/文件；CLAIMED/VERIFIED/UNVERIFIED]
- limitations: [未测、未知、失败、环境限制]
- review: [审查者、SELF 或实际 SEPARATE/INDEPENDENT、方法、覆盖范围、门禁结果]
- acceptance: [ACCEPTED/REJECTED/PENDING/NOT_REQUIRED；适用时记录批准者、候选、范围、时间]
- release: [CANDIDATE/AUTHORIZED/RELEASED/SUPERSEDED；授权引用、目标、真实验证或未执行]
- next_action: [停止、缩小范围、修复、升级或下一授权任务]

**放行前检查：** 候选身份未变；强制门禁全 PASS；必要人类验收满足；授权有效。工作存在不等于已发布。
