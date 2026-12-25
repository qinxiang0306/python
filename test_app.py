import unittest
from models import Task,DailyLog
from app import build_summary


class TestStudyJournal(unittest.TestCase):
    def test_task_duration_and_validation(self) -> None:
        t = Task(
            title="学习列表与字典",
            category="一、语法与控制流基础",
            start_time="2026-12-16 10:00",
            end_time="2026-12-16 12:30",
        )
        assert t.duration_hours() == 2.5
        with self.assertRaises(AssertionError):
            Task(title="    ",category="基础",start_time="2026-12-16 10:00",end_time="2026-12-16 11:00")

    def test_daily_summary_linking(self) -> None:
        t = Task(
            task_id="t100",
            title="掌握异常处理",
            category="二、模块化",
            start_time="2026-12-16 9:00",
            end_time="2026-12-17 18:00",
        )
        l1 = DailyLog(date="2026-12-16",task_id="t100",what_i_did="练习 try/except",start_time="14:00",end_time="15:00")
        l2 = DailyLog(date="2026-12-16", task_id="t100", what_i_did="练习 raise 自定义错", start_time="19:00",end_time="20:30")

        summary = build_summary({"tasks": [t.to_dict()],"daily_logs":[l1.to_dict(),l2.to_dict()]})
        self.assertEqual(len(summary),1)
        self.assertEqual(summary[0]["total_minutes"],150)
        self.assertEqual(summary[0]["earliest_start"],"14:00")
        self.assertEqual(summary[0]["earliest_end"],"20:30")
        self.assertIn("掌握异常处理",summary[0]["related_tasks"])


if __name__ == "__main__":
    unittest.main()