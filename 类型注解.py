# 类型注解就是给变量、函数参数和函数返回值写上“期望的数据类型提示”（比如 name: str、score: int、-> bool）

def calc_average(scores: list[int]) -> float:
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


student_name: str = "小艾"
recent_scores: list[int] = [90, 85, 92]
avg: float = calc_average(recent_scores)
print(f"{student_name} 的平均分：{avg:.1f}")
# scores: list[int]：提示参数 scores 期望是一个“装整数的列表”。
# -> float：提示这个函数返回值期望是浮点数 float。
# student_name: str = "小艾"：提示变量 student_name 的预期类型是字符串 str。