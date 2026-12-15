# 蜗牛 · 爆款推文工坊

![蜗牛举着推文卡片，旁边是工坊的编辑流程：素材分流、三版成稿、原文核对。](assets/brand-kit/02-github-cover.png)

[![开头库 19 类 · 96 组](https://img.shields.io/badge/%E5%BC%80%E5%A4%B4%E5%BA%93-19%20%E7%B1%BB%20%C2%B7%2096%20%E7%BB%84-2271b5?style=flat)](skills/snail-viral-post/references/hooks.md) [![X 发布偏好](https://img.shields.io/badge/X-%E5%8F%91%E5%B8%83%E5%81%8F%E5%A5%BD-527331?style=flat)](skills/snail-viral-post/references/publishing.md) [![Python 校验 零依赖](https://img.shields.io/badge/Python%20%E6%A0%A1%E9%AA%8C-%E9%9B%B6%E4%BE%9D%E8%B5%96-b05212?style=flat)](scripts/lint_tweet.py) [![License MIT](https://img.shields.io/badge/License-MIT-4b5969?style=flat)](LICENSE)

把项目链接或你想写的内容发给蜗牛工坊，它会先挑出一个值得分享的亮点，再从 **19 类、96 组爆款开头**里选写法。它会去掉「重磅上线」「全面赋能」这类 AI 套话，把推文写得像你在跟朋友分享一个好东西。

[怎么用](#怎么用) · [安装](#装好就能开写) · [96 组开头库](skills/snail-viral-post/references/hooks.md) · [English](README.en.md)

## 怎么用

装好后，打开助手，贴上链接或素材，直接说：

> 帮我用蜗牛爆款推文工坊给这个项目写条推文。〈贴项目链接〉

也可以把工具介绍贴过去，说「帮我写条推文，把这个工具推荐给朋友」。工坊会给你 **3 条不同风格的推文**，挑一条最像你平时说话的就行。

想看别的写法，直接说「再换几种风格」。

只想改一句或一段，也可以点名改：「第二版第一句太像广告了，换个自然点的开头。」或者「第三版最后一段有点啰嗦，帮我缩成一句，其他地方就用原稿。」

## 装好就能开写

```sh
git clone https://github.com/hiSevencc/snail-post.git
cd snail-post
```

在仓库根目录选自己的客户端。以下命令适用于 macOS、Linux 和 Git Bash。

| 客户端 | 安装范围 | 复制这一行 |
| --- | --- | --- |
| Codex | 当前项目 | `mkdir -p .agents/skills && cp -R skills/snail-viral-post .agents/skills/` |
| Claude Code | 个人目录 | `mkdir -p ~/.claude/skills && cp -R skills/snail-viral-post ~/.claude/skills/` |
| Gemini CLI | 个人目录 | `mkdir -p ~/.gemini/skills && cp -R skills/snail-viral-post ~/.gemini/skills/` |
| Cursor | 当前项目 | `mkdir -p .cursor/skills && cp -R skills/snail-viral-post .cursor/skills/` |

<details>
<summary>Windows PowerShell 安装命令</summary>

以下装到当前项目的 Codex。其他客户端对应的目标目录见上表。

```powershell
$dest = ".agents/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

[回到「怎么用」](#怎么用) · [完整安装指南](docs/install.md) · [贡献一个开头](CONTRIBUTING.md)
