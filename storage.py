import asyncio
import csv
import json
import logging
from pathlib import Path
from typing import Any

# 14. 日志记录配置：同时输出到控制台和 journal.log 文件
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("journal.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("StudyJournal")


class JsonStorage:
    """08. 文件读写 + 09. JSON/CSV + 10. 异常处理"""

    def __init__(self, filepath: str = "journal_data.json") -> None:
        self.path = Path(filepath)
        self._ensure_file()

    def _ensure_file(self) -> None:
        if not self.path.exists():
            default_data = {
                "tasks": [
                    {
                        "task_id": "demo0001",
                        "title": "掌握 Python 语法与控制流基础（01-05）",
                        "category": "一、语法与控制流基础",
                        "start_time": "2026-12-16 09:00",
                        "end_time": "2026-12-18 18:00",
                        "status": "进行中",
                        "note": "完成变量、字符串数字、条件、循环与四大容器的对齐练习。"
                    }
                ],
                "daily_logs": [
                    {
                        "log_id": "log00001",
                        "date": "2026-12-16",
                        "task_id": "demo0001",
                        "what_i_did": "对齐了字符串切片、f-string 格式化以及 while 循环缩进排错。",
                        "start_time": "14:00",
                        "end_time": "16:00"
                    }
                ]
            }
            self.save_all(default_data)
            logger.info("初始化默认数据文件: %s", self.path)

    def load_all(self) -> dict[str, list[dict[str, Any]]]:
        try:
            with self.path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            logger.error("读取 JSON 失败，返回空结构: %s", e)
            return {"tasks": [], "daily_logs": []}

    def save_all(self, data: dict[str, list[dict[str, Any]]]) -> None:
        try:
            with self.path.open("w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except OSError as e:
            logger.error("写入 JSON 失败: %s", e)
            raise

    def export_summary_csv(self, csv_path: str = "daily_summary.csv") -> str:
        """09. CSV 数据处理：导出关联任务后的每日学习汇总表"""
        data = self.load_all()
        task_map = {t["task_id"]: t["title"] for t in data["tasks"]}
        out_path = Path(csv_path)

        with out_path.open("w", newline="", encoding="utf-8-sig") as f:
            fieldnames = ["日期", "关联任务", "今日完成内容", "开始时间", "结束时间", "投入分钟"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for log in data["daily_logs"]:
                writer.writerow({
                    "日期": log["date"],
                    "关联任务": task_map.get(log["task_id"], "未关联/已删除任务"),
                    "今日完成内容": log["what_i_did"],
                    "开始时间": log["start_time"],
                    "结束时间": log["end_time"],
                    "投入分钟": log.get("spent_minutes", 0)
                })
        logger.info("已导出每日汇总 CSV: %s", out_path)
        return str(out_path.resolve())


async def async_backup_snapshot(storage: JsonStorage) -> None:
    """13. 基础异步编程：模拟异步备份快照"""
    await asyncio.sleep(0.05)
    data = storage.load_all()
    backup_path = Path("journal_backup.json")
    with backup_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info("异步备份完成 -> %s", backup_path)