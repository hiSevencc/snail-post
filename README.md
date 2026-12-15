# 蜗牛 · 爆款推文工坊

![蜗牛举着推文卡片，旁边是工坊的编辑流程：素材分流、三版成稿、原文核对。](assets/brand-kit/02-github-cover.png)

[![开头库 19 类 · 96 组](https://img.shields.io/badge/%E5%BC%80%E5%A4%B4%E5%BA%93-19%20%E7%B1%BB%20%C2%B7%2096%20%E7%BB%84-2271b5?style=flat)](skills/snail-viral-post/references/hooks.md) [![X 发布偏好](https://img.shields.io/badge/X-%E5%8F%91%E5%B8%83%E5%81%8F%E5%A5%BD-527331?style=flat)](skills/snail-viral-post/references/publishing.md) [![Python 校验 零依赖](https://img.shields.io/badge/Python%20%E6%A0%A1%E9%AA%8C-%E9%9B%B6%E4%BE%9D%E8%B5%96-b05212?style=flat)](scripts/lint_tweet.py) [![License MIT](https://img.shields.io/badge/License-MIT-4b5969?style=flat)](LICENSE)

**写推文之前，先想想这事你会怎么跟朋友说。**

蜗牛工坊是给中文 X 创作者用的开源写作 Skill。把链接、简报或几句想法交给它，它会先挑出一个值得分享的亮点，再从 **19 类、96 组爆款开头**里选写法。把「重磅上线」「太炸了」删掉，剩下那句还有意思，推文才读得出人味。

[怎么用](#怎么用) · [安装](#装好就能开写) · [96 组开头库](skills/snail-viral-post/references/hooks.md) · [English](README.en.md)

## 怎么用

### 第一次试写，直接发这句

[装好工坊](#装好就能开写)后，在仓库目录打开助手的新会话。Codex 里用 `$snail-viral-post`，Claude Code 里用 `/snail-viral-post`，也可以直接在对话里点名。第一次可以拿仓库自带的活动简报试写：

```text
用 snail-viral-post 读 examples/partnership/source.md。这是个虚构的付费合作示例。
帮我写三条中文短推，分别讲谁能免费参加、报名要交什么、交完稿能不能收到反馈。
每条都写明是付费合作示例，口气就像给群里的朋友提个醒。
```

你会拿到三篇可以单独复制的正文。比如同一份简报，写给正准备投稿的人，一句「想让编辑看标题，先挑出开头那两段」就够他动手；写给已经交稿的人，开头就换成「表单交了，就能等到编辑改标题吗？」每篇下面都附素材来源、原文摘录和取图位置。[看这次交付的三篇完整样稿](examples/partnership/README.md)

### 换成你自己的素材

**发现一个好工具**，直接贴项目链接。比如你想把 Whisper 推荐给剪播客的朋友：

```text
用 snail-viral-post 看看 https://github.com/openai/whisper，给剪播客的朋友写三条短推。
有一条从这个麻烦说起：记得嘉宾说过哪几个字，却忘了在录音的第几分钟。
```

**接了商业合作**，把活动简报接在这句话后面：

```text
帮我写三版。每版都说清这是合作，先挑读者最关心的一个条件讲透。
报名费、名额和截止时间照简报写，链接放首评。
```

**想发观点、聊热点或辟谣**，把自己的判断和能查到的原文一起贴过来：

```text
这是我看到的说法，下面是原文和我的笔记。帮我写三版。
先把两边对不上的那句话挑出来，我自己的猜测要让读者看得出来。
```

### 选中一版，接着改

直接回「**留第二版。开头还是像公告，换成我会在群里问朋友的那句话，后面的事实和出处都保留。**」想换整组，就说「同一份素材再写三版，一版从现场画面写，一版先提醒容易踩的坑」。想展开成长文，可以说「把第二版写成一篇 X Article」。

发之前，对着稿底的原句核一遍数字和条件，按取图建议配图，再复制正文。想顺手查格式，把正文存成 UTF-8 的 `draft.txt`，在仓库根目录运行：

```sh
python3 scripts/lint_tweet.py draft.txt --strict
```

它会标出星号、超长行和宣传套话。Windows 可把 `python3` 换成 `py -3`。合作方要求主帖带链接时，加上 `--allow-link`。[看一份实际检查结果](examples/open-source/source.md)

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

[回到第一次试写](#第一次试写直接发这句) · [完整安装指南](docs/install.md) · [贡献一个开头](CONTRIBUTING.md)
