import csv
import json

# 1. JSON 示例：有层级结构的数据
study_data = {
    "repo": "秦祥0306/蟒蛇",
    "completed_topics": ["基础", "容器", "函数", "文件"],
    "passed": True,
}

# 写入 JSON 文件（ensure_ascii=False 让中文正常显示，indent=2 方便阅读）
with open("study.json", "w", encoding="utf-8") as f:
    json.dump(study_data, f, ensure_ascii=False, indent=2)

# 读取 JSON 文件，还原成 Python 字典
with open("study.json", "r", encoding="utf-8") as f:
    loaded_json = json.load(f)
print("JSON 里的仓库名：", loaded_json["repo"])
# # 2. CSV 示例：规整的表格数据
# rows = [
#     ["主题", "得分"],
#     ["变量与类型", 90],
#     ["函数与参数", 85],
# ]
# 
# # 写入 CSV 文件（newline="" 是官方推荐写法，避免多出空行）
# with open("scores.csv", "w", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerows(rows)
# 
# # 读取 CSV 文件，逐行拿到列表
# with open("scores.csv", "r", encoding="utf-8", newline="") as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print("CSV 行：", row)