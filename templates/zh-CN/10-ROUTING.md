# 模型、Agent 与资源路由建议
**HAGE-02–05、07–08、11；规范 §3.1 · 可选**
这是决策辅助，不是模型能力榜。真实权限、可取得证据优先于宣传。

- task_id: [合约]
- task_character: [有界批量 / 开放研究 / 实现 / 视觉 / 核验 / 其他]
- required_capability: [推理、访问、运行、模态、上下文]
- risk_profile: [L1/L2/L3]
- available_agents: [模型/平台、已验证能力、工具权限、预算、不确定性]
- selected_executor: [真实选择及权衡]
- selected_reviewer: [所需分离级别；必要时独立数据/方法]
- session_strategy: [新开/续接及理由]
- shared_resources: [写入分区、CPU/GPU/服务约束]
- escalation_triggers: [特定失败、无进展、权限、额度、风险]
- fallback: [替代模型/工具/人类或停止]
- cost_log: [观测到的成本/时间/返工或未知；不编造]

有界工作优先选择成本较低但真正胜任的模型，而不是无条件选最便宜。通过有意义的诊断证据决定升级。不同或更强的模型不自动独立，必须检查实际输入、可信期望值和方法。未协调不得并发重叠修改任务。可由其他胜任 Agent 可靠完成的常规封包不浪费高档额度。
