# LaTeX 写作规范

- 明确的禁用写法由仓库根目录的 `.semgrep.yml` 检查。

- 期刊文献的引文键使用第一作者全名、年份和期刊名称；无出版年份或期刊名的网页资料使用机构名、`NoDate` 和页面标题区分。

- `article/bib.bib` 的文献条目仅允许使用 `@article`、`@conference`、`@thesis` 和 `@report`。`@conference` 必须是真实且已被具体会议或其附属 workshop 接收的文章，须核实接收或发表信息。

- 植物属名和种名使用 `\emph{...}` 标记为斜体；公式中的学名使用适用于数学环境的斜体。

- 行间公式统一使用 `equation` 环境。

- LaTeX 文件中不要混用 Markdown 格式。

- `article/si.tex` 的标题使用 `section`、`subsection` 和 `subsubsection`，标题前不手写 `Text S...` 或章节编号；更细的条目使用普通正文形式的 `1)`、`2)`、`3)`，每组从 `1)` 开始，不使用 `paragraph`、`subparagraph`、`item` 或 `enumerate`。保留 `Supporting Information Figures` 和 `Supporting Information Tables` 标题。

- 修改文章 `.tex` 文件后，人工核对标题空行、已有命令与新增命令的区别、植物学名斜体，以及正文与补充材料的交叉引用；确保引用指向现存内容，引文键均存在于 `bib.bib`。结合上下文判断注释、转义及特殊文本环境。

- 数据来源、覆盖、研究参数、样本数量和结果等事实须有依据，不得臆造。未完成、尚未确定或缺少执行依据的事项统一写为 `% TODO：……` 中文注释，集中放在最近一级所属 `section`、`subsection` 或 `subsubsection` 标题下，与该节写作注释放在一起，并与正文保持空行；普通编号项的待补事项归入所属小节并注明对应事项。同一位置的重复事项可以合并，但须保留独立的信息缺口。现行规则禁止列出的实现信息直接删除，不转存为 TODO；LaTeX 可选参数、数学区间等正常方括号保持原样。


## 导出

将 LaTeX 导出为 Word 时，进入 [tex2docx](skills/tex2docx/SKILL.md)。

- 没有用户明确要求，默认不编译。
- 所有转换：调用 @tex2docx；letter 纸张；左右页边距 3.18cm，上下 2.54cm；`pnas.csl` 引文样式；各级标题不加 x.x.x 序号。
- `main.tex`、`si.tex`：`pnas.docx` 模板，Arial，10pt；`si.tex` 不加行号。
- `response_reviewer1/2/3.tex`：`response.docx` 模板。