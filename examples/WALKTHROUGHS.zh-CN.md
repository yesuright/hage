# 三种演示性走查
**全部为虚构记录，非真实项目执行、真实审批或独立审查。**  
下列 ID 为模拟值。示例用于说明如何填写记录，不可当作真实证据或授权。[English](WALKTHROUGHS.md)

## A — L1：可逆输出修改
**模板：** 仅 01-LIGHTWEIGHT，一份记录。

| 字段 | 模拟填充值 |
|---|---|
| task_id | SYN-L1-01 |
| intent | 将本地格式化脚本的分隔符从逗号改为制表符 |
| scope | 仅 formatter.py、test_formatter.py；禁止发布到互联网 |
| baseline | demo-v1 |
| profile | L1；可逆、隔离、无私有输入 |
| authorization | 模拟 Owner 预授权上述文件的编辑及 G1 通过后的本地合并；合约无需额外人类目标验收 |
| gates | G1 强制：预期输出且仅变更两个获准文件；测试及 Diff |
| acceptance_required | 模拟合约无需另行验收 |
| candidate_id | demo-v2 |
| changes | 分隔符和回归测试 |
| evidence_refs | 模拟 E1：测试 3/3；E2：两个文件的 Diff |
| limitations | 仅合成输入；无真实运行证据 |
| review | SELF；虚构场景内 G1 PASS |
| acceptance | NOT_REQUIRED |
| release | 虚构本地合并 AUTHORIZED；未实际发布 |
| next_action | 实际使用时，获准合并后进行读回；否则保持候选 |

**预期流程：** 一份记录，无需额外 ZIP，无需为获准的低风险操作反复询问 Owner。

## B — L2：证据缺失
**模板：** 02 + 03 + 04 + 07；修复时使用 09。PR 或目录即可，不必使用 ZIP。

| 字段 | 模拟填充值 |
|---|---|
| task_id | SYN-L2-01-R1 |
| intent | 修复报告生成器，不改变输入格式 |
| scope | 生成器及测试；schema.json 受保护 |
| baseline | demo-report-B0 |
| authorization | 模拟 Owner 允许范围内编辑；无发布权限 |
| profile | L2；跨会话、回归风险 |
| gates | G0 基线/范围；G1 输出回归；G2 输入格式保护 |
| candidate_id | demo-report-C1 |
| evidence_refs | 模拟候选源码及声称 PASS 的日志；原始输入夹具缺失 |
| review_separation | SEPARATE（演示；共享实现，缺原始夹具） |
| review | G0 PASS；G1 BLOCKED（夹具不可取得）；G2 PASS（模拟 schema 差异） |
| limitations | 无法真实复跑输入回归 |
| acceptance | 按模拟合约 NOT_REQUIRED |
| release | CANDIDATE；不具备发布资格 |
| state_entry | B0 正式版，C1 候选，G1 阻塞 |
| next_action | 用 09 修订：取得获准夹具或重新批准缩小目标；复核 G1，不复制旧 PASS |

**预期流程：** 换模型复述 PASS 并不增加证据。缺少关键材料不应标 PASS。无真实发布。

## C — L3：技术通过，主观验收否决
**模板：** 02 + 03 + 04 + 05 + 06 + 07 + 09；切换会话再用 08。

| 字段 | 模拟填充值 |
|---|---|
| task_id | SYN-L3-01-R1 |
| intent | 生成六秒原创、自然的动画动作 |
| scope | 仅候选动画；冻结角色骨架及素材受保护 |
| baseline | demo-rig-B0（冻结身份） |
| authorization | 模拟 Owner 授权制作候选；另需候选绑定发布批准 |
| profile | L3；主观目标、长生产链、受保护素材 |
| gates | G0 基线；G1 帧率/时间；G2 局部姿态/接触数值；G3 骨架保护 |
| candidate_id | demo-motion-C1 |
| evidence_refs | 模拟原生动画、抽帧、数值、原基线 |
| review_separation | 虚构场景内 INDEPENDENT：从冻结输入独立复算数值，非真实核验 |
| review | 虚构范围内 G0–G3 PASS |
| limitations | 数值不能证明动作自然 |
| owner_acceptance | REJECTED（虚构人类认为动作僵硬） |
| release | CANDIDATE；不具备资格，未发布 |
| state_entry | B0 仍为正式版本；C1 目标验收否决 |
| next_action | 保留 C1，测试新候选；不得重标旧技术结果 |

**预期流程：** 只有经过新授权、审查的候选才能进入验收/发布。C1 证据作为历史保留。此例源于复杂创意工程的一类常见问题，不分发或呈现任何私有项目素材。
