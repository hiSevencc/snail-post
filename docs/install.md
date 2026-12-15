# 安装 / Installation

克隆仓库 / Clone the repository

~~~sh
git clone https://github.com/hiSevencc/snail-post.git
cd snail-post
~~~

Skill 本体在 `skills/snail-viral-post/`。整目录复制可保留开头库、发布偏好、合作写作指南和图标。写稿由你使用的 Agent 完成。Python 仅供仓库里的可选格式检查器使用。

Copy the entire skill folder into the skills directory of your client. The examples and the optional Python CLI stay in the downloaded repository.

| 客户端 / Client | 当前项目 / Project | 个人目录 / User | 如何找到 / Discover |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | 在项目中新开会话，输入 `$snail-viral-post`。 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | 输入 `/snail-viral-post`，再写委托。 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` | `~/.gemini/skills/` | 在项目根运行 `gemini skills list --all` 查看名称，在任务里点名使用。 |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/` | `~/.cursor/skills/` | 在 Agent 对话中输入 `/`，搜索 `snail-viral-post`。 |

## 在当前项目试用 / Project install

从解压或克隆后的仓库根目录运行。下面以 Codex 为例；使用其他客户端时，把第一行的目录替换成表格中对应的项目目录。如果已有自行修改的同名 Skill，请先保存改动再更新。

Run from the repository root. Set the first line to your client's project path. For a user-wide install on macOS or Linux, use a path such as `"$HOME/.agents/skills"`. In PowerShell, use `Join-Path $HOME '.agents/skills'`. These commands also refresh matching files in an existing installation.

**macOS / Linux**

```sh
skill_dir=".agents/skills"
mkdir -p "$skill_dir"
cp -R skills/snail-viral-post "$skill_dir/"
```

**Windows PowerShell**

```powershell
$skillDir = '.agents/skills'
New-Item -ItemType Directory -Force $skillDir | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $skillDir -Recurse -Force
```

也可以用文件管理器把 `snail-viral-post` 整个文件夹拖入目标目录。若拿到的是独立 Skill 压缩包，解压后同样复制其中的同名文件夹。最终入口应该形如 `.agents/skills/snail-viral-post/SKILL.md`，名称只出现一层。

## 验证 / First run

在安装好的项目中新开会话，粘贴[开源工具案例](../examples/open-source/README.md)中的委托。在另一个工作目录试用时，请同时粘贴素材正文或提供可访问的素材路径。

Expect three short Chinese posts with separate source notes and screenshot suggestions. Compare the facts with the [input brief](../examples/open-source/source.md). For a clean uninstall, remove just the installed `snail-viral-post` folder from the destination you selected.
