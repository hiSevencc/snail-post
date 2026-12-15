# 蜗牛 · 爆款推文工坊

![蜗牛举着推文卡片，旁边是工坊的编辑流程：素材分流、三版成稿、原文核对。](assets/brand-kit/02-github-cover.png)

[![开头库 19 类 · 96 组](https://img.shields.io/badge/%E5%BC%80%E5%A4%B4%E5%BA%93-19%20%E7%B1%BB%20%C2%B7%2096%20%E7%BB%84-2271b5?style=flat)](skills/snail-viral-post/references/hooks.md) [![X 发布偏好](https://img.shields.io/badge/X-%E5%8F%91%E5%B8%83%E5%81%8F%E5%A5%BD-527331?style=flat)](skills/snail-viral-post/references/publishing.md) [![Python 校验 零依赖](https://img.shields.io/badge/Python%20%E6%A0%A1%E9%AA%8C-%E9%9B%B6%E4%BE%9D%E8%B5%96-b05212?style=flat)](scripts/lint_tweet.py) [![License MIT](https://img.shields.io/badge/License-MIT-4b5969?style=flat)](LICENSE)

**写推文之前，先想想这事你会怎么跟朋友说。**

蜗牛工坊是给中文 X 创作者用的开源写作 Skill，专门帮你去掉推文里的 AI 味。拿仓库里的模拟活动举例。简报到了 AI 手里，很容易变成「重磅活动，赋能创作者」。可要是发给一个正愁标题的朋友，你多半会说：「你上次卡在标题上的那篇稿子，要不要拿去试试？报名只交原标题和前两段，编辑会挑三篇给建议。」[看这份简报](examples/partnership/source.md)

工坊先在素材里找这个亮点，再从 **19 类、96 组爆款开头**里挑合适的写法。有账可算，就把差价摆出来；有个容易漏看的条件，就像提醒朋友一样先说一句。删掉「好家伙」「太炸了」，剩下的细节还能让人想读第二句，这个开头才留。

把链接、合作简报或随手记的观点发给它，默认会收到三篇不同角度的推文。挑最像自己口气的那篇，正文可以直接复制。原句、出处和配图该截哪一屏，都在稿子下面。

[安装试写](#装好就能开写) · [翻 96 组开头](skills/snail-viral-post/references/hooks.md) · [看三版合作稿](examples/partnership/README.md) · [English](README.en.md)

## 同一份 Whisper 文档，两种开头

| 普通 AI 常见写法（示意） | 蜗牛工坊写给做字幕的人 |
| --- | --- |
| Whisper 凭借强大的多语言能力，全面赋能内容创作者，轻松实现高效转写与翻译。 | 明明选了翻译，怎么出来的还是中文？如果你用的是 Whisper 的 turbo 模型，连翻译参数都填对了，也会拿到原语言的文字。 |

右边那句来自 Whisper 命令行示例下方的一条备注。换成剪播客的读者，同一个项目还有另一条值得发的推。[Whisper 官方命令行说明](https://github.com/openai/whisper/blob/31243bad24cc746f07d4c8bfdd2d974872cb1803/README.md#command-line-usage)

### 拿到手的一份完整交稿

```text
剪播客最挠头的，是记得嘉宾说了什么，却忘了在第几分钟。

用 Whisper 把访谈录音转成 SRT 字幕。

搜到记得的那几个词，上一行就是这段话的起止时间。

照着时间回去听一遍，再决定从哪儿下剪刀。

准备本地跑的话，记得先装好 ffmpeg。
```

- **素材来源**　[Whisper 安装说明](https://github.com/openai/whisper/blob/31243bad24cc746f07d4c8bfdd2d974872cb1803/README.md#setup) · [SRT 字幕的写出格式](https://github.com/openai/whisper/blob/31243bad24cc746f07d4c8bfdd2d974872cb1803/whisper/utils.py#L251-L262)
- **原文摘录**　安装说明写着 “It also requires the command-line tool `ffmpeg` to be installed on your system”。字幕代码里的 `{start} --> {end}\n{text}` 对应时间码和下一行的原话。
- **取图建议**　用文本编辑器打开一段可公开的访谈字幕。搜嘉宾说过的几个词，把高亮的原话和上一行时间码截在同一张图里。读者看一眼，就知道该回哪一段听。

[另一份完整案例：同一个开源检查器的三篇成稿](examples/open-source/README.md)

## 装好就能开写

先下载仓库，或在终端运行下面两行。

```sh
git clone https://github.com/hiSevencc/snail-post.git
cd snail-post
```

**macOS / Linux / Git Bash** 在仓库根目录选自己的客户端，复制对应的一行。

| 客户端 | 安装到哪里 | 安装命令 |
| --- | --- | --- |
| Codex | 当前项目 | `mkdir -p .agents/skills && cp -R skills/snail-viral-post .agents/skills/` |
| Claude Code | 个人目录 | `mkdir -p ~/.claude/skills && cp -R skills/snail-viral-post ~/.claude/skills/` |
| Gemini CLI | 个人目录 | `mkdir -p ~/.gemini/skills && cp -R skills/snail-viral-post ~/.gemini/skills/` |
| Cursor | 当前项目 | `mkdir -p .cursor/skills && cp -R skills/snail-viral-post .cursor/skills/` |

<details>
<summary>Windows PowerShell 安装命令</summary>

同样从仓库根目录运行。第一行选安装位置，下面以 Codex 为例。Claude Code 填 `"$HOME/.claude/skills"`，Gemini CLI 填 `"$HOME/.gemini/skills"`，Cursor 填 `".cursor/skills"`。

```powershell
$dest = ".agents/skills"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination $dest -Recurse -Force
```

</details>

开个新会话，说你平时会说的话就行。Codex 可以直接点名 `$snail-viral-post`，Claude Code 可以用 `/snail-viral-post`。项目级安装请在对应项目里开会话。[完整安装指南](docs/install.md)

| 你手头的事 | 可以直接发给助手的话 |
| --- | --- |
| 刚发现一个好工具 | 用 snail-viral-post 看看这个项目，帮我写三条推。先来一条我愿意丢进群里的。〈贴链接〉 |
| 接了一个推广 | 这是合作简报。给我三版，讲清楚是合作，谁能参加、要花多少钱。链接放首评。〈贴简报〉 |
| 想换个口气 | 再换三个开头。一版写成我打开页面看到的画面，一版先提醒最容易踩的坑，最后一版你挑。 |

## 手里有什么，就从哪儿起笔

| 手里的素材 | 第一段可以怎么写 |
| --- | --- |
| 开源工具、Agent Skill、AI 工作流 | 尽早点名，挑一步读者能照做的操作。安装门槛放在动手前。 |
| 合作推广、活动简报 | 把合作关系讲明白。免费活动也值得问一句，交了稿，谁真能拿到反馈？把资格和限制写进正文。[看合作稿](examples/partnership/README.md) |
| 新闻、更新、优惠 | 挑出这次到底改了哪一条，以及哪些人今天就得调整原来的做法。 |
| 日常观点、热点吃瓜、辟谣 | 观点从你亲眼看到的细节写起。传言就把流传的那句话和一手原文摆在一起，按时间讲清目前能确认哪一段。 |
| 实验复盘、X Articles 长文 | 从一次具体结果往回讲，找出哪一步改了判断。记录里有耗时和条件，就把它们一起写出来。长文默认交一篇。 |

### 19 类、96 组开头怎么挑

| 你想写的角度 | 开头库里的一句 |
| --- | --- |
| 时间实验 | 「这项测试跑到什么时候才算结束？」 |
| 反向避雷 | 「充值之前，先确认要的格式能不能导。」 |
| POV 现场 | 「工具跑完了，人还在翻原文找那句话。」 |
| 二选一 | 「愿意多配一次环境，还是每次手动上传？」 |

每个开头旁边都写着用它需要什么证据。手里真有两周的运行记录，才用「连跑了 14 天」起笔。[按素材翻完整开头库](skills/snail-viral-post/references/hooks.md)

## 发之前，让脚本抓一次错

在仓库根目录，把三行待发正文交给校验器。下面这条可以直接在 macOS、Linux 或 Git Bash 里跑，有 Python 3 就够了。

```sh
printf '%s\n' '重磅官宣' '**赋能创作者**' 'https://example.com' | python3 scripts/lint_tweet.py --strict
```

```text
1: warning PR  考虑将「重磅官宣」改成具体动作
2: error STAR  正文出现星号
2: warning PR  考虑将「赋能」改成具体动作
3: warning LINK  考虑将链接放入首评
```

这次退出码为 `1`。星号会报错，单行超过 35 个字符、宣传套话、多标签和主帖外链会提醒。`--strict` 会把提醒也拦下来。合作简报要求主帖带链接时，加 `--allow-link` 放行这一项。Windows 用户可以把正文存为 UTF-8 文件，运行 `py -3 scripts/lint_tweet.py draft.txt --strict`。[查看文件用法](examples/open-source/source.md)

短推默认一行一句、句间留空，标签通常用 0–1 个。首评放资料链接、结尾留一个读者真能回答的问题，都可以随这条稿子的用途调整。[X 发布偏好](skills/snail-viral-post/references/publishing.md)

[贡献一个开头](CONTRIBUTING.md) · [版本记录](CHANGELOG.md) · [MIT 许可](LICENSE) · [蜗牛品牌图](assets/brand-kit/README.md)
