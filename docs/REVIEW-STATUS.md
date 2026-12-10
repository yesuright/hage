# Review status / 审查状态

**v0.1.0 public preview — technical basis P4-R3**

The technical candidate was independently reviewed in a separate ZCode/DeepSeek session (environment model identifier `deepseek/deepseek-flash`), reused across three rounds. The reviewer authored independent software and decoded-video checks and five negative controls, with shared Python/Pillow/FFmpeg tooling. This is separate-session review, not external certification, security assurance or a controlled comparative benchmark.

| Round | Result |
|---|---|
| P4-R1 | REWORK_REQUIRED; F1–F11 identified; original software matrix and visual technical checks reproduced |
| P4-R2 | F1–F11 closed; F12 Windows default-encoding regression identified; F13–F15 notes |
| P4-R3 | F1–F15 closed; six review gates PASS; READY_FOR_OWNER_REVIEW; zero new blocker/major/minor findings |

P4-R3 input archive SHA-256: `7ff90d5ec2f5966e7dcc5a834421f8a71c0e102783be28bbbd52cf7b11883c2f`. Independent review archive SHA-256: `3953af6a019659b712e23062cce53f00738994e8d0baab7107f3826d3edbb2b5`. Raw internal logs are not distributed because they contain local paths and private working context. This summary records the actual findings; it is not a signed attestation.

The reviewer ran full verification in real Windows CP936 default encoding (UTF-8 mode 0), normal and isolated invocation, and explicit UTF-8 mode. Nine software rows matched; eight of eight seeded defects were prevented by combined gates, three of eight by the functional check alone. All five independent negative controls behaved as expected, seven optimized Python entry points refused, and unlisted files were rejected. Both six-second motion clips passed technical bounds; the Owner's relative preference was B, absolute acceptance for both remains PENDING. See [Owner observation](OWNER-OBSERVATION.md). Publishing a demonstration of this pending state does not authorize either visual candidate for production use.

Remaining nonblocking notes: frozen demo report code reads an ASCII-only config with default encoding; this works in the reviewed environments and would need explicit encoding if future data becomes non-ASCII. Pre-review status wording has been updated for publication. The release wrapper (documentation status, licensing, contribution and CI files) is an Owner-authorized post-review packaging change, not a new independent review. Technical source, frozen candidates and original media are preserved. Author-side full verification is required on the release archive.

**中文：** P4-R1 发现 F1–F11；P4-R2 关闭此 11 项并发现 Windows 编码回归 F12；P4-R3 在真实 Windows CP936 默认编码下完成正常、隔离及显式 UTF-8 模式完整验证，F1–F15 全部关闭，G0–G5 全通过，无新增阻断/重大/轻微问题。三轮复用另场 ZCode/DeepSeek 独立审查会话，共用工具链，不等于外部认证。软件 9/9 矩阵一致、组合门禁阻止 8/8 人为缺陷、功能门禁单独 3/8；五项负控符合预期、优化模式 7/7 拒绝、未列文件被拒绝。两段视频技术通过，但 Owner 仅相对偏好 B，绝对验收 PENDING。发布这个演示不代表批准生产使用。冻结合成示例的默认编码读取仅涉及 ASCII 配置，为非阻断 NOTE。发布层更新状态、许可、贡献和 CI，不声称再次独立审查；原技术源码、冻结候选与媒体保持不变。原始内部日志不公开。
