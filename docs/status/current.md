> 2026-12-17 PR #46：已推送 `94f674b`。Mac M1–M5 真人验收通过，含 990153f 修复与 94f674b 小窗复测。M4 CPU 自检成功，dc103da4 实际设备 cpu，36/36，退出码 0。[双平台打包](https://github.com/KYLeonis/ai-physics-tracker/actions/runs/50021495895)和 Windows 测试通过。Mac 测试前两次均因 GitHub 托管 arm64 运行器容量不足而取消，[第二次](https://github.com/KYLeonis/ai-physics-tracker/actions/runs/50021494501/job/154205744749)未执行任何步骤。已提交[第三次同源 Mac 重跑](https://github.com/KYLeonis/ai-physics-tracker/actions/runs/50021494501/job/154216988297)。已在 [PR #46 评论](https://github.com/KYLeonis/ai-physics-tracker/pull/46#issuecomment-7801930645) 通知第二作者补验 17100633117。下一步核对 Mac 测试与 Windows 回传，均通过后处理六份文档冲突并内部集成。未合并。

> 2026-11-14 历史记录：PR #46完整审查F1–F7已修复、复审关闭，候选源码38628ba，同源Mac/Windows tests/packaging、产物核对与Mac本机包冒烟均PASS。下一步停在人审门禁，等待第二作者Windows、用户Mac按[真人验收步骤](../../publication/plans/windows-followup-human-review.md)反馈，两边通过才合入codex/ejp-p6-4-release。见[集成计划](../../publication/plans/windows-followup-integration.md)与[权威状态](../../publication/STATUS.md)。main、公开发布、CUDA/G5/学生pilot另排；下方11/11及main旧状态是历史快照。

> 2026-12-17：通用产品线及 PR #45 暂停。EJP 既有训练与再训练、教师模型导入与跨平台重开、完整科学数据导出与恢复，以及新用户引导均已由第一作者确认通过，无需重复验收。引导依据为后加入的第二作者走通完整流程，未另行开展外部学生试点。

> 发行时记录：P6.4 Mac测试发行已完成（2026-10-09）：v0.1.0公开prerelease，Mac arm64 DMG与11项发行资产核对通过，source/tag54638e4同源双平台CI绿、Independent Review Approve with limitations。App为ad_hoc未公证；Windows完整实机/CUDA及新GUI HR、学生/teacher-import/完整导出恢复验收仍待补，P6正式生产门禁未全部关闭。MIT不变，工作分支暂不集成。 权威进度见publication/STATUS.md。

> 2026-11-11：第二作者Windows适配审查完成，[报告与main同步步骤](../../publication/windows-coauthor-review-and-sync.md)。双方远程main同为7abd517；10个新增提交在论文基线上的codex/windows-followup。新分支Windows CI为FAIL，已复现环境复用与快捷键问题；未验实机项目继续待验。下一步先修F1–F4，再拆分通用/论文补丁验证集成。本轮仅文档；以下main状态为历史快照，不覆盖远程main实际进度。

> 双作者联动建议已补入上述报告第8节：同一主仓库、任务分支与PR接力，逐项记录修复SHA/验证/Windows复测。尚无源码修复提交；未配置协作者权限或发送通知。

> 2026-10-31：第二作者开发/Windows测试交接包已按用户追加要求精简至约2.53GB，仅附5段约65°代表原片和3短片，位于 `~/Documents/APT_Coauthor_20261031/`；素材与校验详见[交接记录](../../publication/coauthor-handoff.md)。下一步由第二作者按包内任务单完成CPU/教师导入/跨平台重开，再补CUDA与干净机器证据。实机门禁状态不变，通用main历史停点不变。

# Current Status

> 以下保留main通用线历史状态；论文线按上方当前摘要及[publication/STATUS.md](../../publication/STATUS.md)执行，不依据下方main阶段停点判断论文线进度。

> 项目"现在在哪、下一步做什么"的**唯一权威运行时入口**——不知道该做什么时先读这个文件。
> 每个开发会话结束时由 Agent 更新（规则见 `docs/workflow.md` §11.3）；人类可随时手写修改，人类改动优先于 Agent 的判断。
> 本文件是运行时入口，**不是历史日志**：与当前工作无关的条目随手移出（Phase 历史见 roadmap，finding 见 `docs/reviews/`，实现历史见 git log）。

- 最后更新：2026-09-18（Agent-first Workflow 2.0 升级；Phase 5 已收官，等待 Phase 6 立项指令）

## Current

- **Phase**：阶段间停点 —— Phase 5 已完成（2026-09-18）；Phase 6 — Advanced Physics Analysis 尚未立项
- **Subphase / Slice**：无（等待用户立项指令）
- **Development Mode**：Build Mode（Phase 6 立项后的主模式；见 `docs/workflow.md` §13）

## Next Recommended Action

**等待用户启动 Phase 6 — Advanced Physics Analysis 的立项/设计工作。** 下一次开发会话先读本文件 → `docs/roadmap.md` Phase 6 → 现有 kinematics/charts 契约（`docs/spec/data-model.md`、ADR-0008/0009）→ 写 `docs/spec/phase6-requirements.md` 与 Phase 6 master plan；此后每个 subphase mini-plan 按新模板包含 Agent Context Pack 与 Review Gate。不要从收尾会话直接开始 Phase 6 实现。

## Active Constraints

当前仍然影响下一步的规则（只列规则本身，细节以引用为准；新任务不得破坏）：

**数据与科学契约**

- raw 层只存像素；世界坐标是 `CalibrationTransform` 的派生结果，`pixel_` / `world_` 前缀严格分层
- `frame_index` 是 int、时间是 float 秒；换算只经 Timeline 纯函数（nominal 模型 `frame/fps_nominal`，非 VFR 引擎）
- 缺测展开为 NaN 并按连续段滤波：不跨 NaN 段求导、不静默插值、短段按既定缩窗规则（ADR-0008）
- 平滑微分 = SG 先平滑后微分，默认 window=7 / polyorder=2（ADR-0008）
- 预测永不自动成为 ground truth：completed infer 只是候选，显式 Activate/Replace/Clear 原子事务才改观测
- Accept 不产生 ground truth；Correct 才写 manual 并保留 prediction provenance
- `FrameSelectionResult` 只含帧号，不创建 TrackPoint
- 验证比较资格三态 clean / contaminated / unknown，fail-closed；series ID 相同 ≠ 可独立比较（Resume 祖先暴露）
- 被 train run 引用的 validation series 拒绝物理删除（Undo 路径同守卫）
- 保存清空应用内 Undo；激活产物指纹为 size-only（已接受的风险）

**工程约束**

- decoder 交付对象走 `queue.SimpleQueue` + 无参 Qt signal 唤醒：禁止 worker 线程直接 emit 携带 Python 对象的 queued signal（Windows heap corruption 教训）
- 训练强制 fresh per-run DLC 目录（复用旧目录会导致 shuffle 编号错位）
- Windows 真机 / CUDA 验收已批准延期至 Phase 9 打包前
- Phase 5.6 AC-9 改善目标缺口已归档（最佳 −3.3%，未达 ≥5%）：不重开、不改口径，留待独立保留帧或第二视频再评估

## Relevant Risks / Historical Context

- High-risk 改动（schema/持久化、坐标/时间语义、数值算法、拟合/不确定度、Undo/Redo、AI 激活、后台并发、打包/迁移）默认触发 Independent Review，在 mini-plan Review Gate 提前声明（`docs/workflow.md` §10.2）
- **P6R-02 教训**（[pre-phase6-project-review.md](../reviews/pre-phase6-project-review.md)）：不得从 ID 本身推断科学有效性——同 series 也可能因祖先训练暴露而不可比；历史 RMSE 未改写，资格为 compute-on-read
- **P6R-01 教训**：Undo/Redo 必须维护 Track / run / 引用的一致事务，越依赖原子拒绝（回归：`tests/test_undo_run_integrity.py`）
- `Closed` finding 只代表当时证据下关闭；再触同一 invariant 时经 mini-plan Context Pack 引用（`docs/workflow.md` §6.3）

## Recently Completed

- **Agent-first Workflow 2.0 升级（2026-09-18，分支 `docs/agent-workflow-2.0`）**：引入 Agent Context Pack、Cold-start Protocol 2.0、risk-based Review Gate / PR 流程、Source of Truth 分工表、Development Modes、finding 继承规则；重写 subphase-plan 模板，current.md 改为运行时入口结构。顺手修正过期事实：repo 可见性 Private→Public、architecture.md ADR 索引补 0009–0016、AGENTS.md 移除已删除的 CODE_OF_CONDUCT.md 条目。
- **Phase 5 收官（2026-09-18）**：5.7 R1/R2 CLOSED + 最终 Human Review 通过；全量 **804 passed**，双平台 CI 绿（[run 35319559409](https://github.com/KYLeonis/ai-physics-tracker/actions/runs/35319559409)）。Phase 5.0–5.7 全部完成；AC-9 缺口保持归档。各 subphase 交付与 review 见 `docs/status/phase-5.*-plan.md` 与 `docs/reviews/`。
- **Pre-Phase 6 Stabilization（2026-09-16，已合并）**：P6R-01/02/03/04 及 R1 补漏（P6R-02-R1 / 03-R1 / 05）全部关闭，生命周期见 [pre-phase6-project-review.md](../reviews/pre-phase6-project-review.md) §17–19 与 [pre-phase6-stabilization-review.md](../reviews/pre-phase6-stabilization-review.md)；**Phase 6 Entry Gate：READY**。
- **Windows CI heap corruption 根治（2026-09-16）**：根因为 decoder worker 线程 emit 携带 Python 对象的 queued Qt signal；`_DecodeDeliveryBridge` 修复 + 4 项回归（取证与细节见 git log `fix/windows-ci-crash` 与 pre-phase6 review §5）。
