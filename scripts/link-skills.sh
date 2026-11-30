#!/usr/bin/env bash
# 将每个共享技能分别链接到 Claude Code 和 Codex，同名的本地技能保留原位。
set -eu

skills_dir=$(CDPATH= cd -- "$(dirname -- "$0")/../.agents/skills" && pwd -P)
# 默认安装到当前用户目录，也可以指定临时目录验证链接。
user_dir=${AGENT_SKILLS_USER_DIR:-$HOME}
status=0

link_skills() {
    local destination=$1 skill source target

    if [[ "$destination" -ef "$skills_dir" ]]; then
        printf '目标仍指向整个共享目录，请先恢复独立目录 %s\n' "$destination" >&2
        status=1
        return
    fi

    mkdir -p -- "$destination"
    for skill in "$skills_dir"/*; do
        [[ -d "$skill" ]] || continue
        source=$(CDPATH= cd -- "$skill" && pwd -P)
        target="$destination/${skill##*/}"
        [[ "$target" -ef "$source" ]] && continue
        if [[ -e "$target" || -L "$target" ]]; then
            printf '同名入口已存在，已保留 %s\n' "$target" >&2
            status=1
            continue
        fi
        if ln -sn -- "$source" "$target"; then
            printf '已连接 %s -> %s\n' "$target" "$source"
        elif [[ ! "$target" -ef "$source" ]]; then
            status=1
        fi
    done
}

link_skills "$user_dir/.claude/skills"
link_skills "$user_dir/.agents/skills"
exit "$status"
