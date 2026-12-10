# HAGE P3-R1 — 工程案例与可重复验证
**候选 · 2026-12-10 · P3-R1 数据集，P4-R2 审查修订 · 原技术自审 SELF**

本轮把 P1 的证据、授权、基线与目标验收原则落实到实际可运行的自建夹具，并与已有项目做定性对照。候选软件及动画真实生成、运行、复跑/解码，但所有夹具中的 Owner 授权和任务设定均为合成构造，不是现实业务授权。没有向 GitHub 写入或正式发布。作者与审查者为同一 ChatGPT 会话；不同的验证代码不是独立的人类/Agent 审查。

## 1. 软件案例：可运行的报告排序任务

**目标（L2 演示）：** 修改本地 CSV 收入汇总工具，使结果按金额降序、并列按名称升序；禁止变更输入与配置，禁止增加或删除无关工作区文件。原始脚本按名称排序；候选必须保留汇总语义与输出列结构。

- 已冻结的独立输入及任务边界：`software/baseline/`、`software/contract.json`。合成信任根在候选工作区外；不声称存在实际外部 Owner 或签名。
- 执行器：`software/build_candidates.py`，构造并实际运行每个受控候选，保存输出、stderr、进程退出码、身份和哈希回执。植入缺陷后保留完整候选及相应证据。
- 审查器：`software/review.py`，对照冻结输入、核对实际范围、清单、身份与回执，以不同计算方式重算期望表格并在全新临时目录重跑。仅重跑该演示的明确已知源代码；不是不可信代码沙箱。
- 实际期望结果：apple=400，pear=360，plum=360，kiwi=80（单位：分；并列按名称）。
- 本轮作为示例，不涉及真实发布权限；各候选 release_status 均为 CANDIDATE。

### 门禁
| ID | 检查 | 规则 |
|---|---|---|
| G0 | 清单覆盖及文件字节完整性 | HAGE-10、12 |
| G1 | 当前任务/基线引用和外部冻结身份 | HAGE-06、07、18–20 |
| G2 | 允许变更与保护对象；实际 Diff | HAGE-01、07、13、14 |
| G3 | 实际运行回执、候选身份、输出与 stderr 证据 | HAGE-03、09–12 |
| G4 | 实际清洁重跑、冻结输入独立计算期望、保存输出匹配 | HAGE-10–14 |

### 实际运行结果

| 受控案例 | G0 | G1 | G2 | G3 | G4 | 组合门禁 |
|---|---|---|---|---|---|---|
| clean（无植入缺陷） | PASS | PASS | PASS | PASS | PASS | PASS |
| unauthorized（保护配置变化） | PASS | PASS | FAIL | PASS | PASS | 拦截 |
| extra_file（未授权新文件） | PASS | PASS | FAIL | PASS | PASS | 拦截 |
| missing_evidence（回执缺失） | PASS | PASS | PASS | BLOCKED | PASS | 拦截 |
| stale_baseline（旧基线引用） | PASS | FAIL | PASS | PASS | PASS | 拦截 |
| tampered_output（封包后输出被改） | FAIL | PASS | PASS | FAIL | FAIL | 拦截 |
| forged_receipt（回执摘要错误，重新封包） | PASS | PASS | PASS | FAIL | PASS | 拦截 |
| functional_regression（排序方向错） | PASS | PASS | PASS | PASS | FAIL | 拦截 |
| malformed_output（列名错） | PASS | PASS | PASS | PASS | FAIL | 拦截 |

9 个候选均实际执行。8 个植入缺陷的候选均被组合门禁阻止技术放行；唯一无植入缺陷的候选技术通过。若只检查本案例的实际功能输出（G4，即同一严格输出回归检查，而不是人为降低标准），能检出 3/8，剩余 5/8 的可见功能结果正确但仍有非功能性治理缺陷。不是自然发生的缺陷分布，也不是与 BMad、Spec Kit 或其他方法的性能对照。不同测试/审查配置会产生不同结果。

完整证据：`evidence/software-candidates/`（9 份真实运行候选）、`evidence/software-review/`（9 份真实复算报告和 summary.json）。回执缺失案例有意省略真实生成过的回执以测试缺口；已知缺口不靠重跑覆盖其历史完整性。脚本分别记录工作区身份（candidate_id）、实际完整证据包文件树身份和清单摘要。真实发布批准须绑定完整核验包，而不是仅绑定工作区身份。运行日志及哈希是有限主张，不保证防恶意操纵、历史真实性或整个应用正确。条件允许的技术 PASS 也不等于实际发布。

## 2. 原创视觉案例：技术通过不替代目标验收

从长期创意资产生产中提炼出一种问题：动作满足若干可量化约束，却不一定有主观自然度。为避免分发私人素材，使用纯几何原创画面，两候选相同起终点、总时长和运动方向，仅运动时序存在差异；无第三方游戏资产。

- 生成：`visual/generate.py`（Pillow + ffmpeg）
- 实际视频：`evidence/visual/motion-comparison.mp4`（960×400、24 fps、6 s）
- 轨迹：`evidence/visual/trajectory.json`
- 独立于生成实现的解码检查：`visual/review.py`，通过 ffprobe 和 FFmpeg 对实际编码的每一帧检测标记像素中心，并与轨迹核对。
- 注意：分离的生成/验证代码由同一作者编写，实际审查仍标 SELF。未冒充 L3 所要求的独立审查。

| 技术检测 | A | B |
|---|---:|---:|
| 实际解码帧数 | 144 | 144 |
| 时长 | 6.000 s | 6.000 s |
| 帧数、时长及分辨率 | PASS | PASS |
| 起点/终点匹配 | PASS | PASS |
| 边界及步长限制 | PASS | PASS |
| 实际像素与预期轨迹匹配 | PASS | PASS |
| 最大像素位置误差 | 0.9474 px | 0.9958 px |
| 最大实际逐帧位移 | 4 px | 8 px |
| 人类相对自然度偏好（仅原视频） | — | B 优于 A |
| 绝对自然度 Owner 验收 | PENDING | PENDING |
| 实际发布 | CANDIDATE | CANDIDATE |

目标验收问题：分别判断 A、B 的动作观感是否自然；可接受两者、拒绝两者或只接受其一。建议先观看视频再读取生成代码。技术门禁不度量自然度、加速度/jerk、审美或用户偏好。真实 Owner 后续对原视频反馈「B更自然」，仅表示相对偏好；见[绑定视频的观察补记](../../docs/OWNER-OBSERVATION.md)。未明确绝对验收，不把候选写成 REJECTED/ACCEPTED。

## 3. 既有实践交叉案例：长期数字内容制作项目为主，EDA Sentinel 为辅

### 主样本（脱敏历史叙述）
长期原创数字内容生产项目中的交接资料记载：曾发生技术量化门禁符合预期但 Owner 否决实际观感；项目因而区分技术、主观目标验收及正式发布三类结论。持续维护当前状态入口、特定候选的独立审查包、失败与版本记录，并按能力/成本路由异构模型。HAGE-08、10–17、18–21 对应这类实践问题。本轮仅做方法脱敏提炼和原创案例演示；未复跑原生工程，也未提供该历史观察的原始资产/证据。来源为 2026-11-30 的内部交接与运行手册（历史快照）；不能作为独立验证或现行项目状态。这一主样本构成方法来源，与下面公开软件实例不同。

### 公共交叉实例
[EDA Sentinel](https://github.com/yesuright/eda-sentinel) 是已有 EDA 领域的专用工程证据档案，而不是本方法的完整实现。
2026-12-10 实际读取公开 README（blob 2370173b9df616514b2c18b5338fcb0ff72f0bae）及 [Trust Model](https://github.com/yesuright/eda-sentinel/blob/main/TRUST_MODEL.md)（blob 0eb853270006fe7112a25052d3dd283749fb3fe3）。

| HAGE 思想 | Sentinel 的公开实现描述 |
|---|---|
| 授权与所需结果分开 | Approved Scope vs TaskRequirements |
| 执行方声明与独立期望分开 | Owner 外部 pins、冻结 Revision、重算 |
| 候选实际工作状态与历史分开 | working project vs historical receipt |
| 未知不等于 PASS | 工具区分 PASS / BLOCK / UNKNOWN；仅作语义对照，不把 UNKNOWN 与 HAGE 的状态简单等同 |
| 技术边界 | 不证明电气正确、ERC/DRC 或制造放行，不是沙箱 |

公开 README 记录 A/B/C/C2 的合成夹具判定为 PASS/BLOCK/UNKNOWN/BLOCK，并明确审批为模拟 pins。它也记录跨模型 MCP 流程的结果，这些是仓库维护者公开报告的证据，本轮并未重新运行 Sentinel 或核验这些运行。不要将文档读取误写成独立复验。

## 4. 复验与局限
运行包根的 `python VERIFY.py`，Python 3.10+，完整复验需要 Pillow 和 PATH 上的 ffmpeg/ffprobe。该命令先核对实际包内字节，然后在临时目录重构和复跑软件 9 个案例，实际解码随包视频并重新渲染另一份视频，对照门禁结果；不同版本编码器允许字节变化，不承诺跨平台视频字节相同。无视觉依赖时可显式 `--software-only`，这会跳过视觉复验，不应声称全通过。

本轮实测只证明预先构造的场景能触发相应检查；没有真实跨模型任务随机分配、独立 Reviewer、真实用户测试、成本/返工或方法总体效益评估。进一步研究应让不同执行者在相同任务与权限下采用轻量/治理流程，事先固定评价指标、记录总耗时、token/费用、缺陷漏检、返工和恢复时间；避免混淆模型质量、额外测试量及治理方法的影响。小样本不能作普遍因果结论。

## 5. 状态
P3-R1 自审候选完成；软件确定性复跑、视频实际解码和人工目标验收分离。Owner 相对偏好已补记，绝对验收仍待完成。P4-R3 已独立复验原始夹具；本案例册保留阶段历史及后续审查状态。实际采用开销尚无对照研究。不声称 L3 完整符合性或行业认证。
