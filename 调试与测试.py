# 调试（Debugging）和测试（Testing）在编程里是确保代码“能跑通、没算错、改完不崩”的两道防线：
# 调试（Debugging）——“抓虫子”：代码跑报错了，或者结果不对时，顺着线索一步步定位“错在哪一行、变量当时变成了什么值”，并把它修好。
# 测试（Testing）——“做体检”：提前写好一组检查规则，用来验证代码在各种正常、边界甚至异常输入下，结果是不是都符合预期。每次改完代码跑一遍测试，就能确认“修好新地方的同时，没把旧功能改坏”。
# 假设这是你要测试的业务函数
def calc_next_step(current_step: int, max_steps: int) -> tuple[int, bool]:
    next_step = current_step + 1
    done = next_step >= max_steps
    return next_step, done


# 测试函数：用 assert 检查“实际输出 == 预期输出”
def test_calc_next_step() -> None:
    # 1. 正常情况：第 1 步走到第 2 步，还没结束
    assert calc_next_step(1, 3) == (2, False)

    # 2. 边界情况：第 2 步走到第 3 步，刚好结束
    assert calc_next_step(2, 3) == (3, True)


if __name__ == "__main__":
    test_calc_next_step()
    print("所有测试通过！")
