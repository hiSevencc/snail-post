<h1 align="center">
  <img src="assets/brand-kit/02-github-cover.png" width="960" alt="蜗牛 · 爆款推文工坊">
</h1>

<p align="center"><strong>把项目链接和随手记下的想法，写成你愿意发给朋友的中文推文。</strong></p>

<p align="center">
  <a href="#怎么用">看一次试写</a>　·　<a href="#装好就能开写">安装工坊</a>　·　<a href="README.en.md" lang="en">English</a>
</p>

蜗牛工坊先从素材里挑出一个值得告诉朋友的细节，再从 **19 类、96 组爆款开头**里试写。一个容易漏看的字、一步终于省掉的操作，都值得单独写一条。用这些细节换掉「重磅上线」一类的 AI 套话，留下你平时说话的口气。

## 怎么用

装好后，打开助手，贴项目链接，或者直接说说这个工具能做什么。

> 帮我用蜗牛爆款推文工坊写一下这个工具。把修改前后的两版文案贴进去，它会把改过的字标出来。

工坊会给你三条不同风格的推文。拿这款工具举例，单看开头就能选出你想发的那一条。

<p align="center">
  <img src="assets/opening-proofs.png" width="680" alt="三种开头节选。从场景写：两份文件都叫「最终版」，到底改了哪句？从用法写：把两版文案贴进去，改过的字就亮了。从反差写：「可以公开」和「不可以公开」，只差一个字。">
</p>

**想换个风格**　直接回「再换几种风格，来一版更随意的。」

**只改一句或一段**　「留第三版。第一句我喜欢，把最后一段缩成一句，其他地方照旧。」

## 装好就能开写

先克隆仓库，再点开你用的客户端，在仓库根目录运行对应命令。

```sh
git clone https://github.com/hiSevencc/snail-post.git
cd snail-post
```

<details>
<summary><strong>Codex</strong> · 当前项目</summary>

macOS / Linux / Git Bash

```sh
mkdir -p .agents/skills
cp -R skills/snail-viral-post .agents/skills/
```

Windows PowerShell

```powershell
$dest = ".agents/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

<details>
<summary><strong>Claude Code</strong> · 个人目录</summary>

macOS / Linux / Git Bash

```sh
mkdir -p ~/.claude/skills
cp -R skills/snail-viral-post ~/.claude/skills/
```

Windows PowerShell

```powershell
$dest = "$HOME/.claude/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

<details>
<summary><strong>Gemini CLI</strong> · 个人目录</summary>

macOS / Linux / Git Bash

```sh
mkdir -p ~/.gemini/skills
cp -R skills/snail-viral-post ~/.gemini/skills/
```

Windows PowerShell

```powershell
$dest = "$HOME/.gemini/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

<details>
<summary><strong>Cursor</strong> · 当前项目</summary>

macOS / Linux / Git Bash

```sh
mkdir -p .cursor/skills
cp -R skills/snail-viral-post .cursor/skills/
```

Windows PowerShell

```powershell
$dest = ".cursor/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

装好后，在项目里打开新会话就能[开始试写](#怎么用)。

---

[浏览开头库](skills/snail-viral-post/references/hooks.md) · [完整安装指南](docs/install.md) · [贡献一个开头](CONTRIBUTING.md) · [MIT 许可](LICENSE)
