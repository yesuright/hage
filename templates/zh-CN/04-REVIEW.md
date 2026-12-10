# 审查记录 — 独立评估流程
**HAGE-03、10–16、22 · L2/L3**
使用实际合约、候选与证据，而非仅复述执行报告。此模板本身不是独立性证书。

- task_id: [合约引用]
- candidate_id: [独立匹配的身份或未知]
- baseline: [真实引用]
- reviewer: [实际人员/会话/模型/工具]
- review_separation: [SELF/SEPARATE/INDEPENDENT，真实理由]
- shared_dependencies: [同模型、脚本、数据、提示、环境或信任根]
- actual_access: [可访问产物、工具、原生状态及不可取得项]
- methods: [命令、观察、复算、负控]
- evidence_refs: [审查者实际产生或独立取得的证据]
- coverage: [总体/分母、选择、时间、已测和未测]
- limitations: [明确限定]
- mandatory_gates: [原任务合约，不静默改变]

| gate_id | 标准 | result | evidence_refs | 实际审查分离级别 | 覆盖/限制 |
|---|---|---|---|---|---|
| G0 | [原标准] | PASS/FAIL/PARTIAL/BLOCKED/NOT_TESTED | [引用] | SELF/SEPARATE/INDEPENDENT | [范围] |

| finding_id | 严重性/受影响范围 | 实际证据 | 复现/影响 | 建议修复 |
|---|---|---|---|---|
| F1 | [阻断/非阻断] | [引用] | [方法] | [针对性] |

- technical_conclusion: [按范围，不作全局声明]
- owner_acceptance: [必要决策/状态独立记录，不模拟]
- release_recommendation: [符合条件 / 不符合 / 缩小范围再授权；非发布批准]
- next_action: [修复、取证、Owner 验收或停止]

## 可直接使用的审查指令
将实际候选匹配任务与冻结或观察的基线，读取真实材料及原始记录。必要时在干净或独立取得的环境进行获准检查，验证关键失败情形、副作用及清单覆盖，而不是只运行随包验证器。声明实际分离级别与共享依赖。哈希仅能证明与可信期望字节匹配，不单独证明正确性或来源。关键证据缺失按情况标 BLOCKED、NOT_TESTED；不得假定 PASS。不要修改候选、扩大权限或冒充 Owner。带范围和证据精确报告缺陷。
