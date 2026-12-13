# 模块与包
# 模块类似于一个文件（就是一个 .py 文件，里面放了一堆相关的函数、变量或类。）
# 包类似于一个文件夹（包（Package）：就是一个装了多个模块的文件夹（通常里面会放一个 __init__.py 文件，用来表示这是一个 Python 包，现代 Python 也支持无 __init__.py 的命名空间包，但写上更规范、兼容更好）。）
# 方式 1：从包里导入模块，再用“模块名.函数名”调用
# from study_tools import helpers
# print(helpers.calc_pass_rate(6, 6))  # 100.0

# 方式 2：直接从模块里导入具体函数
# from study_tools.helpers import calc_pass_rate
# print(calc_pass_rate(5, 6))          # 83.33333333333334