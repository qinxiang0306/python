# 日志记录（Logging）在编程里，简单理解就是：让程序在运行过程中，把“发生了什么、关键数据是什么、哪一步出错了”按时间顺序写下来（打印到控制台或存进日志文件）。
# 光靠 print() 临时看：适合写小程序时顺手看一眼，但代码一多、跑得久，或者出错发生在半夜/后台时，print() 既看不到历史也分不清严重程度。
# 用日志记录：能自动带上时间戳、日志级别（比如 INFO 普通提示、WARNING 警告、ERROR 报错），还能同时输出到屏幕和文件里，出了问题顺着时间线翻记录就能定位。
import logging

# 1. 配置日志：显示时间、级别、消息内容
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logger = logging.getLogger("demo_app")


def run_step(step_name: str, ok: bool) -> None:
    logger.info("开始执行步骤：%s", step_name)
    if not ok:
        logger.error("步骤失败：%s", step_name)
        return
    logger.info("步骤完成：%s", step_name)


run_step("load_data", True)
run_step("evaluate_result", False)