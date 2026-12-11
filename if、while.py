# 1. for 循环：按顺序遍历数字（1 到 5）
print("--- for 循环演示 ---")
for num in range(1, 6):
    if num == 3:
        continue  # 遇到 3 跳过本次打印，继续后面的数字
    print("当前数字：", num)

# 2. while 循环：当条件满足时重复执行
print("--- while 循环演示 ---")
count = 3
while count > 0:
    print("倒计时：", count)
    count -= 1  # 每次减 1，保证最终 count 会变成 0，从而停止循环
print("时间到！")