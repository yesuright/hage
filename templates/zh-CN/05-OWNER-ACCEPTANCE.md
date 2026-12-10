# Owner 目标验收
**HAGE-04、13–16 · L1–L3**
需要时，实际目标验收必须由人类作出。Agent 可整理记录，不得虚构决策。技术 PASS 不等于目标被接受。

- task_id: [合约]
- candidate_id: [准确的被审候选]
- authority: [指定人类、真实角色]
- acceptance_required: [是/否、合约理由]
- objective: [实际目标]
- review_ref: [独立记录的技术结果]
- observation_method: [实际使用、肉眼观察、实物测试或其他]
- coverage: [看过/测过哪些对象；质量标准；未观察内容]
- decision: [ACCEPTED/REJECTED/PENDING/NOT_REQUIRED]
- scope: [精确接受或否决部分]
- reason: [真实意见、主观问题、限制]
- time: [决策时间或待验]
- decision_ref: [Owner 消息或真实批准记录，不虚构签名]
- next_action: [修复、缩范围、停止或放行资格审查]

不得推定发布授权。若 Owner 同时批准发布，另存真实授权、候选及目标；否则保持 CANDIDATE。
