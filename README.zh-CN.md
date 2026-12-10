# HAGE — 人类主导的 Agent 工程协作

**开发预览 · v0.1.0**  
[English](README.md)

HAGE 是一套实用的、以证据为基础的协作方法论，用于协调跨模型、执行环境和会话的 AI Agent。

Agent 声称完成任务，不等于任务已经得到验证。HAGE 分离执行、实际证据审查、人类目标验收与发布授权。它是适用于工程和创作的轻量协作协议，不是新的 Agent 运行框架。

## 几分钟即可开始
- 小型可逆任务：使用 [L1 单记录模板](templates/zh-CN/01-LIGHTWEIGHT.md)。
- 较长期或跨 Agent 项目：阅读 [快速入门](QUICKSTART.zh-CN.md)，按需复制 [任务合约](templates/zh-CN/02-TASK-CONTRACT.md) 和其他模板。
- 高影响或主观任务：选择 L3，冻结候选身份，实施风险相称的独立检查与候选绑定授权。

[核心规范](SPECIFICATION.zh-CN.md) 定义 22 条规则；[模板库](templates/zh-CN/) 是可选 Markdown 载体，而非固定目录或强制技术栈。用户可以手动在工具间传递任务和获准证据。不需要安装特定框架。

## 证据与案例
- [三个虚构流程走查](examples/WALKTHROUGHS.zh-CN.md) 展示不同治理等级如何降低或增加流程负担。
- [可运行工程案例](examples/runnable/P3-CASEBOOK.zh-CN.md) 包含实际合成软件、受控缺陷和真实复跑。组合检查检出 8/8 植入缺陷，同一严格功能检查单独检出 3/8。这是有意构建的夹具，并非与其他方法的比较基准。
- [原创运动对照](examples/runnable/evidence/visual/motion-comparison.mp4) 包含两个 6 秒片段，技术边界相同。两者技术检查通过，真实人类观察认为 [B 更自然](docs/OWNER-OBSERVATION.md)，没有推断绝对验收或发布。
- [相关工作及研究动机](docs/RELATED-WORK.md) 说明已有实践与适用范围。

## 复验候选
Python 3.10+；视觉案例另需 Pillow 及 PATH 上的 ffmpeg/ffprobe。

请下载并解压源代码归档，或在 Git 克隆目录中运行 `git archive --format=zip -o ../hage-source.zip HEAD` 后在克隆目录之外解压。在解压根目录运行以下命令；精确文件清单会拒绝 Git 元数据等额外文件。

```sh
python VERIFY.py
```

如无法进行视觉复验，明确使用 `python VERIFY.py --software-only`。验证器检查冻结候选清单、模板结构、示例状态逻辑与实际软件/视频产物。它不是安全沙箱、独立认证或符合性的证明。仅运行封闭自建示例源码，不用于执行不可信外部候选代码。

## 范围与状态
HAGE 可与规格驱动开发、敏捷、代码审查、CI 并用。它本身不保证正确性、独立性、安全性或通用性能提升。方法和模板来自长期多 Agent 工程的实践归纳；实际采用开销的对照研究尚未完成。P4-R3 技术候选已通过针对性独立复审；见[审查状态](docs/REVIEW-STATUS.md)。

[许可和署名](LICENSE.md)：文档、模板及原创示例数据/视频采用 CC BY 4.0；Python 示例和验证代码采用 MIT。由 [yesuright](https://github.com/yesuright) 维护。参见[贡献指南](CONTRIBUTING.md)与[变更记录](CHANGELOG.md)。
