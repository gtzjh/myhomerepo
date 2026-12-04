---
name: pds
description: 编写或修改 Python 脚本或 Python 包中的 Python 代码时使用
---

- 任何时候都优先使用面向过程的函数式开发，除非用户的要求只能通过面向对象的方式实现
- 任何时候都不优先用 CLI 参数作为输入
- 任何时候都不使用 `Pydantic` 参数校验
- 任何时候都优先使用 `f-string` 进行字符串格式化而不是 `%` 占位符
- 任何时候都仅仅使用 `logger = logging.getLogger(__name__)` 来构建日志输出器而不要再做过多的日志设置
- 涉及网络请求，优先使用 `tenacity` 来设置错误重试
- 任何时候都优先使用 `Path` 包来进行文件操作而不是 `os`
- 任何时候都让全局变量统一放在模块顶部并大写


涉及数据处理代码测试时，调用 `$synthetic-data-workflow` skill，以构建或检查开发、测试用合成数据
