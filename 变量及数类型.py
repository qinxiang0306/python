# 1. 定义不同类型的变量
topic_title = "变量及数据类型"      # str（字符串）
completed_lessons = 1             # int（整数）
completion_ratio = 1 / 15         # float（浮点数）
is_github_public = True           # bool（布尔值）
next_practice_file = None         # NoneType（空值，表示暂未命名）

# 2. 查看变量的值与数据类型
# print("当前主题：", topic_title, "| 类型：", type(topic_title))                         #字符串
# print("已完成数：", completed_lessons, "| 类型：", type(completed_lessons))             #整数
# print("完成比例：", f"{completion_ratio:.1%}", "| 类型：", type(completion_ratio))      #浮点数
# print("是否公开：", is_github_public, "| 类型：", type(is_github_public))               #布尔值
# print("下一文件名：", next_practice_file, "| 类型：", type(next_practice_file))         #空值


#变量名:
score = 10
#输出的10是变量值
print(score)

#数据类型：
#两个整数相加10+20结果是数学上的30
#两个字符串相加"10"+"20"结果是把文字拼在一起 "1020"
# 整数（int）：没有小数点的数字
# 浮点数（float）：带小数点的数字
# 字符串（str）：用单引号 '...' 或双引号 "..." 包起来的文本
# 布尔值（bool）：只有两个值：True（真）和 False（假），通常用来表示状态（比如“是否完成”）或作为判断条件。
# 空值（NoneType / 只有 None 这一个值）：表示“这里目前没有东西 / 空缺”，比如某个变量还没准备好填入实际内容时，先放一个 None


a = 15          # int：可以做加减乘除（如 a + 1 -> 16）
b = "15"        # str：是文字，不能直接和数字相加（b + 1 会报错）
c = 15.0        # float：带小数点的数字
d = True        # bool：真/假状态
e = None        # NoneType：空值

print(type(a), type(b), type(c), type(d), type(e))