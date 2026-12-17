# AGENTS.md

本文件面向在本仓库工作的 Coding Agent（以及人类开发者），帮助其快速理解项目并按统一规范继续开发。请保持本文件简洁、随项目进展持续更新。

## 1. 项目长期目标

AI Physics Tracker 是一个面向物理实验、运动学分析、视频测量和科学教育的**桌面视频跟踪与数据分析平台**：

- 技术基础：DeepLabCut 3.x（PyTorch 路线）+ 传统运动学分析工作流
- 核心体验：用户标注少量代表帧 → AI 训练/微调 → 自动跟踪整段视频 → 修正困难帧 → 再训练 → 高质量运动轨迹 → 物理量计算与导出
- 最终形态：面向普通 Windows 用户的桌面安装程序（无需配置 Python 环境）
- 基准实验：**单摆**（早期重点测试案例，用于建立算法、数据处理与工作流基准）

## 2. 当前 Roadmap（概要）

2026-12-17：通用产品线及 PR #45 暂停。EJP 既有训练与再训练、教师模型导入与跨平台重开、完整科学数据导出与恢复，以及新用户引导均已由第一作者确认通过，无需重复验收。引导依据为后加入的第二作者走通完整流程，未另行开展外部学生试点。 PR #46 候选 `94f674b` 的 Mac M1–M5 已通过，`744262a` 双平台 CI 已通过，待 Windows 补验，见 [当前状态](publication/STATUS.md)。

论文发布线（2026-10-02）：P0–P5已集成；P6.1/P6.2开发交付、独立审查和双平台CI通过，用户确认Mac HR三项均通过，已集成回publication（2f0fc98）。Windows真机G1–G4/G5、CUDA与外部学生pilot按既有裁定延期并保持not_run；P6.3本次Mac开发交付已集成（b6ff20e）、P6.4发行准备进行中，公开tag/Release必须等用户说“发”，ADR-0020保留。权威状态见`publication/STATUS.md`；下表为通用产品线。

2026-10-09 历史范围：P6.4 Mac测试发行已完成（2026-10-09）：v0.1.0公开prerelease，Mac arm64 DMG与11项发行资产核对通过，source/tag54638e4同源双平台CI绿、Independent Review Approve with limitations。App为ad_hoc未公证；Windows完整实机/CUDA及新GUI HR、学生/teacher-import/完整导出恢复验收仍待补，P6正式生产门禁未全部关闭。MIT不变，工作分支暂不集成。收尾进度与下一步以`publication/STATUS.md`为准。

2026-11-11 Windows跟进：第二作者10个适配提交位于`codex/windows-followup`（154f262→6a7a031），双方远程main同为7abd517；新分支Windows CI FAIL，环境复用/快捷键等F1–F4须先修复，实机门禁仍待验。见[审查与同步说明](publication/windows-coauthor-review-and-sync.md)。本轮仅审查/文档，未合并代码；不整分支合入main，不改历史验证结果。

2026-11-14历史范围：PR #46完整审查F1–F7已修复并复审关闭，候选源码38628ba；同源双平台tests/packaging、产物核对与Mac本机包冒烟均PASS，等待双方真人验收。用户Q1–Q3确认仅向`codex/ejp-p6-4-release`内部集成，第二作者Windows实测、用户Mac新交互确认均通过才合并。见[集成计划](publication/plans/windows-followup-integration.md)与[真人验收](publication/plans/windows-followup-human-review.md)。main/公开发行另排，CUDA/G5/学生pilot继续单列；历史FAIL/取消不回写。

| 阶段 | 名称 | 一句话目标 |
| --- | --- | --- |
| Phase 0 | Project Initialization | 仓库、文档、Git 初始化（✅ 已完成） |
| Phase 1 | Project & Data Foundation | Project / Video / Track / Annotation / Calibration 数据体系（✅ 已完成） |
| Phase 2 | Video Analysis MVP | 可用的 GUI + 视频播放 + 手工标记 + 项目保存（✅ 已完成，2026-08-30；Windows 真机验收延后） |
| Phase 3 | Calibration & Physics Engine | 标定、坐标系、运动学计算、基础图表（✅ 已完成，2026-08-31） |
| Phase 4 | Deep Learning Tracking | 接入 DeepLabCut/PyTorch：标注→训练→跟踪（✅ 已完成，2026-09-01；Windows/CUDA 延期至 Phase 9 前） |
| Phase 5 | AI-assisted Annotation & Refinement | 代表帧、困难帧、人工修正、迭代比较、交互重构（✅ 已完成，2026-09-18；AC-9 改善目标明示归档） |
| Phase 6 | Advanced Physics Analysis | θ/ω/α、相图、周期分析、拟合、误差分析（⬜ 待立项） |
| Phase 7 | Model Library | 模型保存、版本管理、应用到新视频 |
| Phase 8 | Export & Scientific Workflow | CSV/Excel/图表/视频导出、项目归档 |
| Phase 9 | Optimization & Packaging | 性能优化、GPU、Windows 打包发布 |
| Phase 10 | Extended Capabilities | 多目标/多关键点/多相机/3D/插件等（范围待定） |

完整版本（目标、交付物、验收标准、技术风险）见 `docs/roadmap.md`。


## 3. 预期技术栈

```text
OS:          Windows 10/11 64-bit（目标平台）；开发亦可在 macOS/Linux
Python:      3.11（DeepLabCut 3.x 支持 3.10–3.12）
AI:          PyTorch（先装 PyTorch 再装 deeplabcut）
Tracking:    DeepLabCut 3.x，PyTorch 引擎
GUI:         PySide6 / Qt（优先评估）
Video:       OpenCV、FFmpeg
Sci Comp:    NumPy、SciPy、Pandas
Plotting:    PyQtGraph（交互）、Matplotlib（导出）
Packaging:   PyInstaller / Nuitka + Inno Setup / NSIS（Phase 9 决定）
```

版本依据与安装注意事项见 `docs/development.md`。

## 4. 项目目录说明

```text
.
├── README.md            # 面向所有人的项目介绍
├── AGENTS.md            # 本文件：Agent 开发指南
├── CODE_STANDARD.md     # 代码规范（写任何代码前先读）
├── LICENSE              # 许可证（MIT，2026-10-02 起）
├── docs/                # 项目文档
│   ├── roadmap.md       # 详细路线图（各阶段目标/交付物/验收标准/风险）
│   ├── architecture.md  # 高层架构设计
│   ├── development.md   # 开发环境、版本选择、跨平台规则
│   ├── workflow.md      # 开发循环说明书（Phase/Subphase/Slice，细则）
│   ├── status/current.md # 当前状态：阶段/任务/下一步（会话先读、收尾必更）
│   ├── templates/       # subphase 计划与 review 模板
│   ├── reviews/         # 独立 review 记录（每 subphase 一个 Review Record）
│   ├── notes/           # 交互与体验记录、改进草案（非规范类观察）
│   └── decisions/       # 架构决策记录（ADR）
├── src/                 # 源代码（Phase 1 起填充）
├── tests/               # 测试（Phase 1 起填充）
├── scripts/             # 开发辅助脚本
├── resources/           # 应用资源（图标、UI 文件等）
├── examples/            # 示例工程/用法（不含大型视频）
└── packaging/           # Windows 打包相关（Phase 9 起填充）
```

## 5. 文档位置

- **当前状态（不知道做什么先读这个）**：`docs/status/current.md` —— 由每个开发会话结束时更新
- **论文发布线（publication worktree 内）**：`publication/README.md`（策略 / scope / 发布流程）、`publication/STATUS.md`（论文线当前状态入口）
- **代码规范（写代码前必读）**：`CODE_STANDARD.md` —— 命名（含领域词汇表）、分层、类型、错误处理、数值代码、跨平台、测试风格
- 开发循环细则（Phase/Subphase/Slice、review、GitHub、Agent 交接）：`docs/workflow.md`
- 路线图：`docs/roadmap.md`
- 架构设计：`docs/architecture.md`
- 开发环境与工作流：`docs/development.md`
- Phase 1 数据体系规范（**实现前必读**）：`docs/spec/data-model.md`（领域模型/时间语义/标定/最小接口）、`docs/spec/project-format.md`（持久化与项目目录）、`docs/spec/phase1-requirements.md`（Phase 1 需求与验收标准）
- Phase 2 视频/GUI 规范：`docs/spec/phase2-requirements.md`；技术栈与分层决策见 ADR-0005
- Phase 5 规划入口：`docs/spec/phase5-requirements.md`（需求与边界）、`docs/status/phase-5-plan.md`（Subphase 顺序与验收）
- 模板：`docs/templates/`（subphase 计划、review）
- 独立 review 记录（Review Record）：`docs/reviews/`（索引见其 README；生命周期规则以 `docs/workflow.md` §6 为准）
- 实现参考与前期调研（开源生态地图）：`docs/research/open-source-project-map.md` —— 实现任何模块前先读其对应小节；各项目源码级细节见 `docs/research/raw/`，仓库快照与校验规则见 `docs/research/README.md`
- 架构决策记录（ADR）：`docs/decisions/NNNN-*.md`（模板见 `docs/decisions/0001-record-architecture-decisions.md`）
- 各顶层目录内有 `README.md` 说明该目录的用途与约定

## 6. 开发循环与 Agent 交接（细则见 `docs/workflow.md`）

**会话进入协议（Cold-start Protocol 2.0，细则见 `docs/workflow.md` §11.1）**：

0. **确认 worktree**：`pwd`、`git branch --show-current`、`git status`，与本任务指派的 Worktree / Expected branch / Role 一致（dual-worktree 规则见 `docs/workflow.md` §10.4）；身处错误 worktree 时停下询问用户，不自行切分支继续工作。
1. 顺序阅读：本文件 → 状态入口（main 线 `docs/status/current.md`；发布线 `publication/STATUS.md`）→ 当前 Phase requirements → Phase master plan → 当前 Subphase mini-plan（含 **Agent Context Pack** 与 **Review Gate**）→ Context Pack 引用的 ADR / finding → 检查仓库（`git status`、`git log --oneline -15`、未提交改动）。
2. 涉及写代码的任务：动手前再读 `CODE_STANDARD.md` 并延续改动点附近代码的既有模式（规范与附近代码冲突时按 CODE_STANDARD.md §1 处理）。
3. 不要求默认通读全部历史 Review Records / ADR——由 mini-plan 的 Context Pack 指向真正相关的材料；轻量任务（局部 bugfix、文案、文档小改）可裁剪为 current.md → 相关文件 → 仓库检查。
4. 执行 status 文件中的 "Next Recommended Action"；若 status 与仓库实际状态矛盾，以仓库为准并先修正 status。

**开发循环**：

```text
Explore → 需要时 Plan（subphase mini-plan：Goal / Context Pack / Scope / AC / Slices / Review Gate）
→ 以 Slice 小步实现 → Verify（测试）→ Self-review
→ Review Gate 声明的 review（Independent / PR 容器 / Human，按风险分级，workflow §10.2）
→ Commit / Integrate → 更新 status → Next
```

**不变式**：数据先行（手工/AI 跟踪统一数据体系，Phase 1 核心目标）；代码进 `src/`、测试进 `tests/`、大文件不入库；重大选型记 ADR（§10）；mini-plan 必含 Agent Context Pack 与 Review Gate，流程强度按 Development Mode 调节（`docs/workflow.md` §13，当前为 Build Mode）；独立 review 的 Reviewer 默认只读，findings 由实现方处置并记入 `docs/reviews/`（细则见 `docs/workflow.md` §6）；完成当前 Phase 后暂停等待下一条指令。

**何时必须暂停并询问用户**：

- 超出当前 Phase/Subphase 范围的改动，或需要修改验收标准本身
- 引入新依赖、替换技术选型、不兼容的接口/数据格式变更（通常同时需要 ADR）
- 删除数据、重写 Git 历史、影响 License 的操作
- spec/roadmap 中已有预期结论，而实际调研结论相反时

**何时可自行决定**（在既有 ADR/spec/roadmap 约束内；执行口径见 `docs/workflow.md` §11.2）：

- 实现细节、命名、文件组织、测试写法、文档措辞、bug 的具体修复方式、Slice 拆分

**会话退出协议**（每次会话结束必须完整执行）：

1. 运行验证（测试 / 验收标准核对）；2. 向用户总结变更（交付可运行增量时，附运行方式与新功能体验步骤，细则见 `docs/workflow.md` §8.1）；3. 更新 `docs/status/current.md`（必做）；4. 同步相关文档；5. 记录决策（必要时 ADR）；6. 按规则提交（subphase/phase 收尾须 push）；7. 在 status 中写出确切的"下一步建议动作"。

## 7. 测试和验证要求

- Phase 1 起引入 pytest；核心数据结构（project/track/annotation/calibration）与物理计算（坐标转换、微分、平滑）必须有单元测试。
- 涉及数值计算的模块测试需使用已知解析解的合成数据（如匀速/匀加速/单摆小角度）。
- GUI 功能以手动验收为主，逻辑尽量从 GUI 层剥离以便测试。
- **GUI 交互的 Human Review**：交付增量包含用户可感知的交互行为（新增交互模式、播放/缩放手感、视觉效果等自动化测试无法判定体验的场景）时，Agent 必须在合并/收尾前发起 Human Review：给出从零启动命令（macOS 已有 `.venv` 时直接给最短命令）、逐条测试步骤（操作 → 预期）、需要用户回答的封闭式问题，然后**停止并等待用户亲自测试的反馈**。不得用 computer-use 或截图自检替代真人测试（节省 token；体验质量只有用户能判定）；offscreen 自动化测试照常执行，Human Review 是其上的补充关卡。细则见 `docs/workflow.md` §5.1。
- Phase 1 领域模型与持久化已有 pytest 覆盖；验证命令为 `python -m pytest`，GitHub Actions 使用 macOS/Windows Python 3.11 双平台运行。

## 8. Git 工作方式

- 默认分支：`main`
- 远程：`origin` → `KYLeonis/ai-physics-tracker`（GitHub，Public；2026-09-18 核实，早期为 Private）
- 认证已配置完成（2026-08-27）：HTTPS 凭据存于 macOS 钥匙串（OAuth token，scope: repo/workflow），`git push` / `git pull` 可直接使用；如凭据失效，通过 GitHub OAuth 设备授权流程重新获取（在 GitHub → Settings → Applications 中可查看/撤销）。
- 提交到 `main` 前在工作分支开发（`feat/p<phase>.<sub>-<topic>`，如 `feat/p1.1-data-model`；杂项用 `fix/<topic>` / `docs/<topic>`）；小规模文档同步可直接提交到 `main`。分支生命周期 = 一个 Subphase，收尾时 `--no-ff` 合并回 `main`（见 `docs/workflow.md` §10）；唯一例外是论文发布线 `publication/*`（长期分支，策略以 `publication/README.md` 为准）。
- 改动按风险分两档流程（判定与细则见 `docs/workflow.md` §10.2，在 mini-plan 的 Review Gate 提前声明）：**Normal-risk**（局部 GUI、文案、小型内部重构、明确 bugfix、测试改进）走 branch → slices → verify → `--no-ff` merge；**High-risk**（schema/持久化、公共数据契约、坐标/时间语义、数值算法与科学计算、拟合/不确定度、Undo/Redo 事务、AI 结果激活、后台生命周期/并发、打包/迁移）预声明 Independent Review，并建议以 PR 作为完整 diff 的观察容器。PR 始终可选，不做强制审批。
- 项目有两个长期 worktree：`ai-physics-tracker/` → `main`（通用产品线），`ai-physics-tracker-ejp/` → `publication/ejp-damped-pendulum`（论文线）。main → publication 用 **cherry-pick** 受控同步（先在 main 修复验证），每次同步在 `publication/STATUS.md` 记录 source commit / 为什么论文需要 / 重新做了什么验证；不默认 merge 整个 main，不用文件复制充当同步。细则见 `docs/workflow.md` §10.4。
- main 分支保护：当前未启用（2026-09-18 核实）；建议最低配置为 prohibit force push / prohibit branch deletion，Release Mode（Phase 9）再评估 required CI / required PR。修改 GitHub settings 由用户人工执行，Agent 不代改。
- **每个 Phase 的收尾提交完成后必须 push 到 origin**，保证远程始终反映最新项目状态。
- 提交信息使用 Conventional Commits（见第 9 节）。
- 严禁提交：视频、模型权重、训练数据集、虚拟环境、构建产物（`.gitignore` 已覆盖，新增大文件类型时同步更新 `.gitignore`）。

## 9. 提交规范

Conventional Commits：`<type>: <description>`，例如：

```text
feat: add project data model and persistence layer
fix: correct frame index off-by-one in timeline
docs: expand Phase 1 roadmap acceptance criteria
chore: initialize AI Physics Tracker project
refactor: extract coordinate transform from calibration module
test: add pendulum synthetic data tests for kinematics
```

常用 type：`feat` / `fix` / `docs` / `refactor` / `test` / `chore` / `perf`。描述使用英文或中英混合均可，但需清晰表达意图。

## 10. 如何记录新的架构决策

重要技术选型（框架替换、数据格式、模块划分变更、打包方案等）需要新增 ADR：

1. 复制 `docs/decisions/_template.md`（或参照 0001）创建 `docs/decisions/NNNN-kebab-title.md`（编号递增）。
2. 内容包含：Status / Context / Decision / Consequences。
3. 在相关文档（README、architecture.md）中链接新 ADR。
4. ADR 一旦接受（Accepted）不再修改内容，推翻时新增 ADR 并将旧的状态改为 Superseded。

## 11. 阶段收尾流程（每完成一个阶段必做）

**每完成一个 Phase（或一个可交付的开发周期），必须按以下顺序收尾，全部完成后才算该阶段结束：**

### 第一步：核对验收标准

1. 打开 `docs/roadmap.md` 中当前 Phase 的验收标准清单。
2. 逐项真实验证后将 `[ ]` 改为 `[x]`；无法完成的项目保留 `[ ]` 并在下方用一行文字说明原因与后续处理方式。
3. 收尾总结须附**交付说明**：阶段成果如何从零运行（环境要求 + 完整命令序列）、新增功能如何体验（具体操作步骤与预期结果）；无可运行变化时免附（细则见 `docs/workflow.md` §8.1）。

### 第二步：同步文档

文档更新是阶段交付物的一部分，不是可选项：

| 文件 | 更新内容 |
| --- | --- |
| `docs/status/current.md` | 更新 Current Phase / Subphase / Slice 标记、Recently Completed、Next Recommended Action（subphase 级收尾也应更新，见 `docs/workflow.md` §8） |
| `docs/roadmap.md` | 顶部"当前阶段 / 最近完成"标记；各 Phase 标题后的状态符号；验收标准勾选 |
| `README.md` | "当前开发阶段"横幅、Roadmap 状态表、"当前项目状态"一节 |
| `AGENTS.md` | 第 2 节概要表中的"当前阶段"标记；如技术栈/工作方式有变，同步第 3、8 节 |
| `docs/architecture.md` | 仅当架构或模块关系有变化时更新 |
| `docs/development.md` | 仅当环境、依赖版本或工具链有变化时更新 |
| `docs/decisions/` | 有新的重要技术决策时新增 ADR 并在相关文档中链接 |

### 第三步：Git 提交并推送

1. 阶段的代码/功能变更与文档同步可以分开提交，但**每次开发周期结束前必须包含一次明确的文档同步提交**，不要让仓库停留在"代码已完成而文档过期"的状态过夜。
2. 提交信息示例：
   - 阶段功能收尾：`feat: complete Phase N — <名称> core deliverables`
   - 文档同步收尾：`docs: close out Phase N — sync roadmap, README and AGENTS status`
3. 收尾提交后执行 `git push`。如果被拒绝且本地领先，先 `git pull --rebase` 再推送。

### 第四步：停止

- 阶段收尾完成后**停止开发，等待下一条指令**再进入下一阶段；不自行开始下一阶段的任何实现工作。
- 下一次开发会话开始时，按第 6 节"会话进入协议"执行：本文件 → `docs/status/current.md` → 相关文档 → 仓库检查 → 从上次停下的位置继续。

## 12. 其他注意事项

- 本仓库刻意**不预生成**未来可能被修改的空 Python 文件；代码文件在需要实现时再创建。
- 源码许可为 MIT（2026-10-02 定）；P6.2 锁定 DLC 3.0.1 的原包许可为 LGPL-3.0-or-later（旧 AGPL 记录已更正）。host 不内嵌 AI 栈；独立 runtime 下载、许可文本及来源见 `packaging/NOTICE-third-party.md`、`resources/runtime/NOTICE.md`。
- 开发模式是 **macOS (Apple Silicon) 开发 → Windows x64 发布（exe）→ 未来 macOS dmg**：PyInstaller/Nuitka 不支持交叉编译，Windows 构建走 GitHub Actions Windows runner，Windows 真机验收（含 CUDA）在自有的 NVIDIA GPU Windows 笔记本上进行；路径分隔符（`pathlib`）、UTF-8 显式编码、Windows 文件锁/路径长度/保留名、Qt 平台差异等规则见 `docs/development.md` §1.1。
