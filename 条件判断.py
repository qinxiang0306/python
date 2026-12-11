# if：如果……（第一个条件）
# elif：否则如果……（前面没成立时，再检查下一个条件，可以写很多个）
# else：否则……（以上条件全都不成立时的兜底选项，可选）
# 1. 多分支条件判断（根据完成题数评估学习状态）
finished_tasks = 3

if finished_tasks >= 10:
    status = "进阶阶段冲刺中"
elif finished_tasks >= 1:
    status = "基础起步顺利"
else:
    status = "准备开始第一课"

print("当前状态：", status)

# 2. 结合逻辑运算符（and / or / not）判断复合条件
has_repo = True
has_code = True

if has_repo and has_code:
    print("仓库已有代码，可以继续推进练习！")
elif has_repo or has_code:
    print("已经迈出一步，把另一项补齐就更完整啦。")
else:
    print("先建仓库再写代码吧。")

# 3. 常见易混点：==（值相等）与 is（同一个对象）
a = [1, 2]
b = [1, 2]
print("a == b：", a == b)  # True（两个列表里的内容一样）
print("a is b：", a is b)  # False（它们在内存里是两个独立的列表）