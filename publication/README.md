# EJP Publication Platform — Damped Pendulum

本目录管理 `publication/ejp-damped-pendulum` 分支的 **pendulum-focused undergraduate experiment platform**。目标是在Windows x64和macOS Apple Silicon桌面上，让学生从自己视频完成四landmark测量、DLC自训或教师模型导入、QC、θ/phase/period/energy、M0/M1 ODE拟合和structural identifiability教学交互。

[下载Mac v0.1.0测试版](https://github.com/KYLeonis/ai-physics-tracker/releases/tag/v0.1.0) · [安装/首次启动指南](install-guide.md)

## Planning entry points

2026-12-17：通用产品线及 PR #45 暂停。EJP 既有训练与再训练、教师模型导入与跨平台重开、完整科学数据导出与恢复，以及新用户引导均已由第一作者确认通过，无需重复验收。引导依据为后加入的第二作者走通完整流程，未另行开展外部学生试点。 详见[验收裁定](STATUS.md#2026-12-17-ejp-验收裁定)。

发行时记录：P6.4 Mac测试发行已完成（2026-10-09）：v0.1.0公开prerelease，Mac arm64 DMG与11项发行资产核对通过，source/tag54638e4同源双平台CI绿、Independent Review Approve with limitations。App为ad_hoc未公证；Windows完整实机/CUDA及新GUI HR、学生/teacher-import/完整导出恢复验收仍待补，P6正式生产门禁未全部关闭。MIT不变，工作分支暂不集成。[权威状态](STATUS.md)、[P6.4 mini-plan](plans/p6.4-release-preparation.md)、[安装指南](install-guide.md)。

- [STATUS](STATUS.md)：本线当前状态与确切下一步。
- [第二作者交接](coauthor-handoff.md)：2026-10-31整理的规范命名素材包、Windows测试入口、源码基线与已知缺项。
- [Windows内部集成计划](plans/windows-followup-integration.md)：2026-11-14确认本轮只向论文候选工作分支集成；完整审查F1–F7已修复、复审关闭，当前候选 `94f674b` 的 Mac 真人验收通过，`744262a` 双平台 CI 已通过，待 [Windows 补验](plans/windows-followup-human-review.md)。
- [Windows适配审查与main同步](windows-coauthor-review-and-sync.md)：2026-11-11的原始提交审查与后续分线同步建议，历史失败记录保留。
- [Platform requirements](spec/platform-requirements.md)：产品/科学契约与release-level验收。
- [Scientific Asset Inventory](spec/scientific-asset-inventory.md)：论文方法/结果到源代码、配置、数据库表和输出的只读对应。
- [Scientific profiles](spec/scientific-profiles.md)与[golden evidence](evidence/README.md)：P0.1固定的legacy/student契约、source map及只读验证入口。
- [Experiment/run/result contract](spec/experiment-run-derived-contracts.md)与[ADR-0017](../docs/decisions/0017-publication-project-contract.md)：用户批准的schema2与Save As边界。
- [Runtime contract/evidence](evidence/runtime/README.md)：Mac冻结程序探针，Windows未验证；不是正式installer。
- [PHASE_PLAN](PHASE_PLAN.md)：P0–P6边界、Subphases、依赖、review gates与发行风险。
- [P6封装执行计划](plans/p6-packaging-execution-plan.md)：P6.1–P6.4 mini-plan；P6.1/P6.2已集成，P6.3本次Mac开发交付收尾，P6.4发行准备进行中。

## Baseline

- Product baseline：`62239faee60ad45770d81aeaf2e17abdcada2dfb`。
- Immutable tag：`ejp-damped-pendulum-baseline-phase5.7`。
- Publication line建立日期：2026-09-18；原有Phase5.7的review/CI记录保留。
- 2026-09-19用户明确的新方向：**publication-native scientific development**。核心科学能力和首发打包在本线规划/实现，不等待main Phase6，也不承担main整个通用roadmap。

## Scope / integration

普通Pendulum Mode固定tip/body_top/body_bottom/pivot；保留one Track = one physical point = one DLC bodypart。科学默认来自实际论文科研资产，差异明确记录，不继承main通用值。发行使用lightweight app installer + first-run AI runtime setup；不提供通用pendulum模型或统一训练视频。

通用缺陷仍优先在main修复验证；main适用修复可受控cherry-pick，登记source commit、论文平台需要的原因和本线验证；不机械同步整个Phase。publication-specific分析/交互直接在本线开发，后续subphase集成回publication，不误合main。main状态仍见`docs/status/current.md`；本线会话以`publication/STATUS.md`为准。

不做通用multi-object identity、多相机/3D/任意实验插件、通用model library、论文修改/投稿metadata/Zenodo deposit或新的论文科学补充分析。完整non-goals见requirements。

P0–P5的科学、AI流程、教学交互和导出开发已获用户HR通过，按2026-10-02指令收尾。P3.2历史数值差异保持ADR-0020；学生pilot、Windows副本重开仍未测，发行验收待补；Windows门禁按用户最新裁定保持暂未实机验证；P6开发已执行，完整发行待补，不创建论文submission/published标签。

当前角运动默认规则：student-default-v2，tip + calibrated fixed pivot，辅助role仅诊断。历史v1/legacy与golden不改；见[ADR-0018](../docs/decisions/0018-tip-fixed-pivot-angular-qc.md)、[scientific-profiles §8](spec/scientific-profiles.md)。

2026-10-01：分析支持显式SG窗口/阶数（默认9/3、快捷7/3与5/2），参数随结果保存，短段可求局部导数，缺口不跨越；见[ADR-0019](../docs/decisions/0019-custom-angular-sg-settings.md)与[scientific profiles §9](spec/scientific-profiles.md#9-用户自定义sg2026-10-01)。
