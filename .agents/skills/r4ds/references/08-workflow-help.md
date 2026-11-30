# 第 8 章 工作流程：遇到问题时怎样求助

## 8.1 缩小搜索范围

搜索函数行为时，写明 R、包名和要完成的操作；搜索报错时，保留错误信息原文。用 `Sys.setenv(LANGUAGE = "en")` 后重跑出错语句，可获得便于检索的英文消息。在 Stack Overflow 加上 `[r]` 标签查找已有讨论。[原书 §8.1](https://r4ds.hadley.nz/workflow-help.html#google-is-your-friend)

## 8.2 构造最小可复现示例（reprex）

1. **先复现。** 把所需包的加载语句放在开头，创建全部输入对象，再写触发问题的操作。标出哪一行产生什么结果、原本期待什么。若怀疑包的行为，先核对版本，问题可能已在新版修复。
2. **再缩小。** 删除与问题无关的步骤、列和行，每删一部分就重跑，确认仍出现同一现象。可改用内置数据或手造小对象；若问题依赖类型、缺失值或因子水平，须保留相应特征。对筛选好的对象运行 `dput(x)`，把输出接在示例的 `x <-` 后面，接收者即可重建输入。[示例：缺失值为何让均值变成 NA](../examples/08-mean-missing.md)
3. **最后验证。** 新开一个空白 R 会话，从第一行运行整段示例，核对实际输出或错误。若先报找不到对象或函数，补全依赖后重新验证。这个过程常能直接定位原因。
4. **分享实测结果。** 在本地复制代码，运行 `reprex::reprex()`，将带代码和输出的 Markdown 粘贴到提问处。RStudio Server 或 Cloud 可先选中代码，生成后手动复制结果。[原书 §8.2](https://r4ds.hadley.nz/workflow-help.html#making-a-reprex)

## 8.3 平时积累可检索的线索

作者建议从 tidyverse 博客了解包的变化，从 R Weekly 跟踪更广泛的社区实践。[原书 §8.3](https://r4ds.hadley.nz/workflow-help.html#investing-in-yourself)

## 8.4 本章位置

本章结束对可视化、转换、整理和导入的概览。下一部分继续讨论图形语法、探索性分析和用图传达结果。[原书 §8.4](https://r4ds.hadley.nz/workflow-help.html#summary)
