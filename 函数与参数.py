# 函数名（比如 make_greeting） = 机器的名字或按钮标签。
# 函数体（里面写的代码） = 机器内部固定的加工步骤。
# 调用函数（比如 make_greeting(...)） = 按下开关，让机器按步骤跑一遍，有时还会吐出加工好的结果（return）
def say_hello():
    print("你好，欢迎来到蟒蛇学习仓库！")
    print("今天也继续写一点代码吧。")

#定义好之后不会自动运行，必须“调用”它：
say_hello()
say_hello()  # 可以随时重复调用
# finished_tasks = 3
#
# if finished_tasks >= 10:
#     status = "进阶阶段冲刺中"
# elif finished_tasks >= 1:
#     status = "基础起步顺利"
# else:
#     status = "准备开始第一课"
#
# print("当前状态：", status)
# has_repo = True
# has_code = True
#
# if has_repo and has_code:
#     print("仓库已有代码，可以继续推进练习！")
# elif has_repo or has_code:
#     print("已经迈出一步，把另一项补齐就更完整啦。")
# else:
#     print("先建仓库再写代码吧。")


# 你交给函数加工的“原材料”或“配置选项”，让同一个函数每次干活时能处理不一样的数据。
def greet(name, times=1):
    for _ in range(times):
        print(f"你好，{name}！")


greet("蟒蛇")          # name="蟒蛇"，times 用默认值 1
greet("函数", times=2) # name="函数"，times 改成 2