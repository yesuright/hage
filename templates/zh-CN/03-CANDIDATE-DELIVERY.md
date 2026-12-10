# 候选交付 — 执行 Agent 报告
**HAGE-03、07–13、17 · L2/L3**
报告真实发生的事，不是应当发生的事。保留失败及未完成尝试；区分声明与实际检查。

- task_id: [合约]
- candidate_id: [唯一产物版本/哈希/Commit]
- baseline: [已核实的输入身份]
- executor: [实际执行者、可获得的环境/模型]
- authorization_ref: [适用范围]
- changes: [实际变更对象及非预期副作用；引用 Diff]
- protected_scope_check: [前后对照或可靠等价控制、方法/限制]
- evidence_refs: [授权审查者可取得的原始证据索引]
- limitations: [未支持声明、不可取得输入、已知失败、未测覆盖]
- reproduction: [步骤、工具/依赖版本、seed/参数；不可复现则说明]
- checkpoint: [恢复状态、上一候选及修订关系]
- requested_review: [需审查者/Owner 判断的明确事项]
- delivery_location: [获准路径、PR 或包]

| evidence_id | 声明/检查 | 被检对象及时间 | 方法/环境 | evidence_ref | status | 覆盖/限制 |
|---|---|---|---|---|---|---|
| E1 | [声明内容] | [身份、时间] | [实际步骤] | [文件/日志/引用] | CLAIMED/VERIFIED/UNVERIFIED | [分母、选择、未测] |

| gate_id | 执行者结果 | evidence_refs | 限制 |
|---|---|---|---|
| G0 | PASS/FAIL/PARTIAL/BLOCKED/NOT_TESTED | [E...] | [范围] |

- review_separation: SELF（除非独立场次审查者真实执行并记录）
- owner_acceptance: [按合约 PENDING 或 NOT_REQUIRED；如已有真实 Owner 决策，引用其记录]
- release_status: CANDIDATE [除非另有实际授权及发布证据]
- next_action: [STOP / 针对性修复 / 需要访问 / 下一授权任务]

如本地封包，采用获准载体，清单覆盖全部纳入文件（明确排除清单自身），记录关键身份，按需提供只读验证器。自建清单及自查通过不证明正确或独立。脱敏/省略不可共享数据并说明证据缺口。
