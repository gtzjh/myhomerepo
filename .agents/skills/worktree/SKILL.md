---
name: worktree
description: 用户提到 branch、worktree 或 work tree，或 Agent 在分析任务、制定计划、选择命令时自行用到这些词，就主动加载本技能。任务需要新建分支或独立工作区时也主动加载。用本技能为任务分支和 worktree 命名，在执行任务的机器上创建或复用工作区。
disable-model-invocation: true
---

# 准备独立工作区

先按当前请求选择动作。查看远端 branch、比较分支或解释概念时，直接完成所需的只读操作，无需询问是否建目录。需要为新任务隔离工作时，在命名和选址前进入新建流程。继续已有任务时，按原记录复用。

## 命名与位置

在**执行任务的机器**上，对目标仓库运行 `git -C "$repo" worktree list --porcelain -z`，按 NUL 分隔的字段和记录解析。第一条记录的 `worktree` 是主工作区 `primary`，须为非裸仓库。后续命令均以这个仓库为准。在服务器上使用服务器的 Git 登记和文件系统。

- 名称主体 `name` 为 `YYYYMMDD-HHmm-来源分支-任务短名`。默认取创建时的北京时间（`TZ=Asia/Shanghai date +%Y%m%d-%H%M` 或平台等价方式）。来源取实际派生的本地分支短名，将其中的 `/` 换成 `-`。任务短名用一个目录名说明用途，例如 `login-timeout`。
- worktree 路径 `target` 固定为 `$primary/.worktrees/$name`。修复分支 `branch` 用 `fix/$name`，其他任务沿用项目已有的类型前缀，未约定时直接使用 `$name`。例如目录为 `.worktrees/20261201-0930-main-login-timeout/`，修复分支为 `fix/20261201-0930-main-login-timeout`。
- 默认直接执行下方原生 Git 流程。仅在目标项目自身指定了创建脚本时，核对脚本的命名、位置、检查及回滚约定。约定相符时使用指定入口，补足缺少的 `.tmp` 链接和检查。发现约定冲突或指定入口执行失败时就停止，报告原因与残留。

## 新建任务分支和 worktree

1. **固定基准。** 确定任务的本地来源分支 `source`。核对主工作区的 `git symbolic-ref --quiet HEAD` 为 `refs/heads/$source`，并用 `git --no-optional-locks status --porcelain=v1 -z --untracked-files=all --ignore-submodules=none` 确认干净。用 `git rev-parse --verify "refs/heads/$source^{commit}"` 取得完整提交哈希 `base`。所有这些检查都在 `primary` 中运行。
2. **核对分支名。** `git check-ref-format --branch "$branch"` 的输出须与输入原样相同。用 `git for-each-ref --format='%(refname)' refs/heads refs/remotes` 检查本地分支及远端跟踪引用。对 `git remote` 列出的每个远端，同时检查 `remote.<远端>.fetch` 映射到的本地引用和 `git ls-remote --heads -- "$remote"` 返回的实际分支。未配置 fetch 映射时仍查询远端。对比分支全名以及斜杠分隔的父子名称，如 `fix` 和 `fix/login`。查询失败或存在冲突就报告原因，保留原名和现场。
3. **核对目的地。** 按物理路径确认目标是主工作区 `.worktrees/` 的直接子目录，已有父目录没有符号链接重定向，目标与 Git 元数据目录及其他已登记的独立工作区均不重叠。同一分支在主工作区或其他 worktree 已检出即视为占用。目标路径也须未登记、未占用，包括空目录和失效链接。用 `git -C "$primary" check-ignore -q -- ".worktrees/$name/"` 确认 Git 忽略该路径。已有同名分支或登记时，报告冲突并停止。只有明确续做原任务才进入复用。
4. **创建。** 紧邻创建操作时复核主工作区仍在来源分支、`HEAD` 仍等于 `base` 且工作区干净。使用原生 Git 时，先创建缺少的父目录，再以独占方式 `mkdir "$target"`，记录本次新建目录的身份。目录已存在就停止。随后在刚建的空目录检出固定提交。

   ```sh
   git -C "$primary" worktree add -b "$branch" -- "$target" "$base"
   ```

5. **链接临时目录。** 创建 worktree 后，确保 `$primary/.tmp/` 存在，缺失时用 `mkdir -p "$primary/.tmp"` 创建。若 `$target/.tmp` 未被占用，用 `ln -s ../../.tmp "$target/.tmp"` 创建相对符号链接。已有正确链接时沿用，发现其他文件、目录或链接时保留现场并报告冲突。

   ```text
   项目根目录/
   ├── .tmp/
   └── .worktrees/
       └── <worktree 名称>/
           └── .tmp -> ../../.tmp/
   ```

   用 `git check-ignore` 分别确认主工作区忽略 `.tmp/`、新 worktree 忽略 `.tmp`。目录专用的忽略规则 `/.tmp/` 只匹配目录。如需补充规则，在 Git 公共目录的 `info/exclude` 中添加 `/.tmp` 后重新核对。

## 核验、复用与交接

新建和复用都要比对 Git 登记与实际 checkout。登记应指向目标独立工作区，分支为 `refs/heads/$branch`，且登记有效。用 `git -C "$target" rev-parse --show-toplevel` 和 `git -C "$target" symbolic-ref --quiet HEAD` 核对真实路径和分支。在目标和主工作区分别运行 `git rev-parse --path-format=absolute --git-common-dir`，两处须指向同一物理目录。

- **新建**时，核对目标 `HEAD` 等于固定的 `base`，用 `readlink "$target/.tmp"` 和目录解析确认相对链接指向 `$primary/.tmp/`，并用与主工作区相同的 status 命令确认目标干净。
- **复用**时，从任务交接或项目元数据取原路径、分支和创建时的完整基准哈希。在目标运行 `git rev-parse --verify "$base^{commit}"`，输出须与完整输入一致，再执行 `git merge-base --is-ancestor "$base" HEAD`。允许已有提交和未提交工作。记录缺失或核验失败时保留现场，报告不符之处。
- **成功**后记录 `worktree_path`、`branch`、`base_commit`、当前 `head` 和 `clean`。后续操作显式以该 worktree 为工作目录，任务文件按项目结构放置。
- **失败**时复查登记、本地分支和文件系统。让创建入口处理自身回滚。只清理能确认由本次创建、身份相同、仍空且未登记的目录（从内到外）。保留已登记的 checkout、分支和来源不明的文件，报告失败步骤及残留。复查也失败时指出待核对的位置。
