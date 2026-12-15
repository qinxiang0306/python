# 类是用来描述某一类事物的“图纸”或“模具”，它把这类事物共有的属性（数据/特征）和方法（能做的动作/函数）打包在一起。
class StudyCard:
    def __init__(self, topic, passed=False):
        ...
    def mark_passed(self):
        ...
    def show_status(self):
        ...
card1 = StudyCard("变量与类型", passed=True)
card2 = StudyCard("类与面向对象")
card1.show_status()   # 主题：变量与类型 | 状态：已通过
card2.show_status()   # 主题：类与面向对象 | 状态：未通过
card2.mark_passed()   # 让 card2 执行“标记通过”的动作
card2.show_status()   # 主题：类与面向对象 | 状态：已通过


# 面向对象常见的三个关键词
# 封装：把属性和方法打包进类里，内部状态自己管好，外部通过方法安全地操作。
# 继承：让一个新类直接复用已有类的属性和方法，还能扩展新功能（比如在“打卡卡”基础上衍生出“考试卡”）。
# 多态：不同类的对象，哪怕调用同一个名字的方法（比如都叫 show_info()），表现出来的具体行为也可以不一样。
class TaskTracker:
    # 1. 初始化：每个“任务追踪器对象”创建时，拥有自己独立的姓名和任务列表
    def __init__(self, owner):
        self.owner = owner
        self.tasks = []  # 每条任务存成 {"title": ..., "done": ...}
# 2. 方法：添加任务（修改当前对象的 self.tasks）
    def add_task(self, title):
        self.tasks.append({"title": title, "done": False})
        print(f"[{self.owner}] 已添加：{title}")

    # 3. 方法：把指定任务标记为已完成
    def complete_task(self, title):
        for task in self.tasks:
            if task["title"] == title:
                task["done"] = True
                print(f"[{self.owner}] 已完成：{title}")
                return
        print(f"[{self.owner}] 未找到任务：{title}")

    # 4. 方法：查看当前进度
    def show_summary(self):
        done_count = sum(1 for t in self.tasks if t["done"])
        total_count = len(self.tasks)
        print(f"--- {self.owner} 的任务清单（{done_count}/{total_count} 完成）---")
        for t in self.tasks:
            mark = "√" if t["done"] else "×"
            print(f"  [{mark}] {t['title']}")

# --- 实例化两个独立的对象，各自管好自己的数据 ---
alice_tracker = TaskTracker("小艾")
bob_tracker = TaskTracker("小博")

alice_tracker.add_task("理解面向对象")
alice_tracker.add_task("写类代码示例")
alice_tracker.complete_task("理解面向对象")
#
# bob_tracker.add_task("整理文件读写笔记")
#
# alice_tracker.show_summary()
# bob_tracker.show_summary()