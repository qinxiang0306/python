from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime
import uuid


@dataclass
class Task:
    """学习任务模型（对应 15 个知识模块的任务）"""
    title: str
    category: str                  # 所属大块：基础 / 模块化 / 进阶
    start_time: str                # 开始时间，格式 "YYYY-MM-DD HH:MM"
    end_time: str                  # 结束时间，格式 "YYYY-MM-DD HH:MM"
    status: str = "进行中"          # 状态：未开始 / 进行中 / 已完成
    note: str = ""                 # 任务详情备注
    task_id: str = ""

    def __post_init__(self) -> None:
        # 02. 字符串处理与 03. 条件判断
        self.title = self.title.strip()
        if not self.title:
            raise ValueError("任务标题不能为空")
        if not self.task_id:
            self.task_id = uuid.uuid4().hex[:8]

    def duration_hours(self) -> float:
        """02. 数字运算：计算任务计划/实际跨越的小时数"""
        fmt = "%Y-%m-%d %H:%M"
        try:
            t1 = datetime.strptime(self.start_time, fmt)
            t2 = datetime.strptime(self.end_time, fmt)
            diff = (t2 - t1).total_seconds() / 3600
            return round(max(diff, 0.0), 2)
        except ValueError:
            return 0.0

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["duration_hours"] = self.duration_hours()
        return data


@dataclass
class DailyLog:
    """每日学习日志模型（关联具体任务，用于每日汇总）"""
    date: str                      # 日期 "YYYY-MM-DD"
    task_id: str                   # 关联的任务 ID
    what_i_did: str                # 每日做了什么
    start_time: str                # 当日开始时间 "HH:MM"
    end_time: str                  # 当日结束时间 "HH:MM"
    log_id: str = ""

    def __post_init__(self) -> None:
        self.what_i_did = self.what_i_did.strip()
        if not self.what_i_did:
            raise ValueError("每日学习内容不能为空")
        if not self.log_id:
            self.log_id = uuid.uuid4().hex[:8]

    def spent_minutes(self) -> int:
        """计算当天在该任务上投入的分钟数"""
        try:
            t1 = datetime.strptime(self.start_time, "%H:%M")
            t2 = datetime.strptime(self.end_time, "%H:%M")
            mins = int((t2 - t1).total_seconds() // 60)
            return max(mins, 0)
        except ValueError:
            return 0

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["spent_minutes"] = self.spent_minutes()
        return data