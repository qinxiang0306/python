# 列表（list）[...]：能改的排队清单——按顺序排好，随时能加、改、删（比如今日任务）。
topics = ["变量", "字符串", "条件判断", "循环"]
topics.append("四大容器")  # 在末尾添加一项
print("列表及第1项：", topics, topics[0])
# 元组（tuple）(...)：不能改的固定清单——也按顺序排好，但建好后不能改里面的内容（比如固定坐标 (3, 4)）。
fixed_info = ("Python", 3.14)
print("元组第2项：", fixed_info[1])
# 集合（set）{...}：自动去重的袋子——里面没有重复项，不讲顺序，适合去重或找交集/并集（比如去掉重复的标签）。
raw_scores = [90, 85, 90, 100, 85]
unique_scores = set(raw_scores)
print("去重后集合：", unique_scores)
# 字典（dict）{"键": "值"}：带名字标签的抽屉——不靠第几个找，而是靠“名字（key）”直接拿对应的“内容（value）
progress = {
    "topic": "四大容器",
    "lesson": 5,
    "completed": True,
}
print("当前课程：", progress["topic"])
print("安全获取不存在的键：", progress.get("note", "暂无备注"))