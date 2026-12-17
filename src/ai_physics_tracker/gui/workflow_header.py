"""Phase 5.7 — 常驻工作区导航与状态头（纯展示，不发任务）。

三个稳定工作区（实验设置 / 获取轨迹 / 分析与图表）+ 两行状态：
- 第 1 行：项目 · 视频 · 目标 · 范围 · 保存状态
- 第 2 行：当前采用轨迹 · 预览 candidate · 分析状态 chip

导航只改变视图；任务执行、结果采用、图表更新均不在此发生（设计 §7）。
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QBoxLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

WORKSPACE_SETUP = "setup"
WORKSPACE_ACQUIRE = "acquire"
WORKSPACE_ANALYSIS = "analysis"

_WORKSPACE_LABELS = (
    (WORKSPACE_SETUP, "Experiment setup"),
    (WORKSPACE_ACQUIRE, "Acquire trajectory"),
    (WORKSPACE_ANALYSIS, "Analysis & charts"),
)

# 分析状态 chip 文案（设计 §11.1 的精确措辞，不是"就绪"徽标）
ANALYSIS_CHIP_TEXT = {
    "not_computable": "Analysis: not computable yet",
    "partial": "Analysis: partial — has limits",
    "needs_update": "Analysis: charts need update",
    "latest": "Analysis: charts up to date",
    None: "Analysis: —",
}


class WorkflowHeader(QWidget):
    """窗口顶部常驻头：工作区切换 + 上下文/轨迹/分析状态。"""

    workspaceRequested = Signal(str)
    actionRequested = Signal(str)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._buttons: dict[str, QPushButton] = {}

        self._compact = False
        self._nav = QVBoxLayout()
        self._nav.setContentsMargins(0, 0, 0, 0)
        self._nav.setSpacing(2)
        for key, label in _WORKSPACE_LABELS:
            button = QPushButton(label)
            button.setCheckable(True)
            button.clicked.connect(
                lambda _checked=False, k=key: self.workspaceRequested.emit(k))
            self._buttons[key] = button
            self._nav.addWidget(button)

        self.contextLabel = QLabel("No project")
        self.contextLabel.setWordWrap(True)
        self.trajectoryLabel = QLabel("Current trajectory: —")
        self.trajectoryLabel.setWordWrap(True)
        self.analysisChipLabel = QLabel(ANALYSIS_CHIP_TEXT[None])
        self.analysisChipLabel.setWordWrap(True)
        self.limitationsLabel = QLabel("")
        self.limitationsLabel.setWordWrap(True)
        self.limitationsLabel.hide()
        self.taskStripLabel = QLabel("")
        self.taskStripLabel.setWordWrap(True)
        self.taskStripLabel.hide()

        status_column = QVBoxLayout()
        status_column.setContentsMargins(0, 0, 0, 0)
        status_column.setSpacing(2)
        status_column.addWidget(self.contextLabel)
        status_row = QHBoxLayout()
        status_row.setContentsMargins(0, 0, 0, 0)
        status_row.addWidget(self.trajectoryLabel, 1)
        status_row.addWidget(self.analysisChipLabel)
        status_column.addLayout(status_row)
        status_column.addWidget(self.limitationsLabel)
        status_column.addWidget(self.taskStripLabel)
        self.nextStepLabel = QLabel()
        self.nextStepLabel.setWordWrap(True)
        self.nextStepLabel.setStyleSheet(
            "background: #eaf3ff; color: #172b4d; border-radius: 4px; padding: 4px;")
        status_column.addWidget(self.nextStepLabel)
        next_actions = QHBoxLayout()
        self.nextStepButtons = [QPushButton() for _ in range(3)]
        for button in self.nextStepButtons:
            button.clicked.connect(lambda _checked=False, b=button:
                                   self.actionRequested.emit(b.property("actionId")))
            next_actions.addWidget(button)
            button.hide()
        next_actions.addStretch()
        status_column.addLayout(next_actions)

        self._details = QWidget()
        self._details.setLayout(status_column)
        self.detailsButton = QPushButton("Status")
        self.detailsButton.setCheckable(True)
        self.detailsButton.setToolTip("Show project status, limitations and next steps")
        self.detailsButton.toggled.connect(self._details.setVisible)
        self.detailsButton.hide()
        self._nav.addWidget(self.detailsButton)

        self._divider = QFrame()
        self._divider.setFrameShape(QFrame.Shape.VLine)

        self._content = QHBoxLayout()
        self._content.setContentsMargins(6, 4, 6, 4)
        self._content.addLayout(self._nav)
        self._content.addWidget(self._divider)
        self._content.addWidget(self._details, 1)

        header_rule = QFrame()
        header_rule.setFrameShape(QFrame.Shape.HLine)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)
        outer.addLayout(self._content)
        outer.addWidget(header_rule)

    def setCompact(self, compact: bool) -> None:
        """短窗口中导航横排，详情按需展开，不改变任务或工作区。"""
        if compact == self._compact:
            return
        self._compact = compact
        horizontal = QBoxLayout.Direction.LeftToRight
        vertical = QBoxLayout.Direction.TopToBottom
        self._nav.setDirection(horizontal if compact else vertical)
        self._content.setDirection(vertical if compact else horizontal)
        self._divider.setVisible(not compact)
        self.detailsButton.setChecked(False)
        self.detailsButton.setVisible(compact)
        self._details.setVisible(not compact)

    def setWorkspace(self, workspace: str) -> None:
        for key, button in self._buttons.items():
            button.setChecked(key == workspace)

    def setTaskCard(self, card) -> None:
        """常驻下一步；完整Acquire说明与历史仍由原任务面板显示。"""
        self.nextStepLabel.setText((card.title + (" · " + card.explanation[0] if card.explanation else "")) if card else "")
        self.nextStepLabel.setToolTip("\n".join(card.explanation) if card else "")
        actions = ([card.primary] if card and card.primary else []) + (list(card.secondary) if card else [])
        for index, button in enumerate(self.nextStepButtons):
            button.setVisible(index < len(actions))
            if index < len(actions):
                spec = actions[index]
                button.setText(spec.label)
                button.setProperty("actionId", spec.action_id)
                button.setEnabled(spec.enabled)
                button.setToolTip(spec.reason or spec.hint)

    def setAnalysisChip(self, state: str | None) -> None:
        self.analysisChipLabel.setText(
            ANALYSIS_CHIP_TEXT.get(state, ANALYSIS_CHIP_TEXT[None]))

    def setStatus(self, context: str, trajectory: str,
                  analysis_state: str | None) -> None:
        self.contextLabel.setText(context)
        self.trajectoryLabel.setText(trajectory)
        self.setAnalysisChip(analysis_state)

    def setLimitations(self, limitations: tuple[str, ...] | list[str]) -> None:
        """§11.1 第 2 行：可部分分析时并列限制数量与范围。"""
        self.detailsButton.setText("Status ⚠" if limitations else "Status")
        if limitations:
            self.limitationsLabel.setText(
                "Limits: " + "; ".join(str(item) for item in limitations))
            self.limitationsLabel.show()
        else:
            self.limitationsLabel.hide()

    def setTaskStrip(self, text: str) -> None:
        """分析工作区内 AI 后台任务的常驻提示（设计 §8.2）；空串隐藏。"""
        if text.strip():
            self.taskStripLabel.setText(text)
            self.taskStripLabel.show()
        else:
            self.taskStripLabel.hide()
