# 蜗牛 · 爆款推文工坊

![蜗牛举着推文卡片，旁边是工坊的编辑流程：素材分流、三版成稿、原文核对。](assets/brand-kit/02-github-cover.png)

**中文** · [English](README.en.md)　｜　[开始使用](docs/install.md) · [看三版实稿](examples/open-source/README.md) · [翻开头库](skills/snail-viral-post/references/hooks.md)

你发现一个好工具，最想告诉朋友的是「它帮我省了哪一步」。把 README 交给 AI，开头却变成「重磅上线，全面赋能创作者」。读完还是不知道这工具怎么用。

**蜗牛工坊是给中文 X 创作者的开源编辑 Skill。** 给它一份 README、更新日志或合作简报，它会挑出读者关心的细节，默认写三篇角度不同的推文。每篇正文都能单独复制，下面附对应原句、出处和取图位置。

## 同一条功能，怎么写成推文？

拿工坊自带的格式检查器举例。素材里有这样一句：「正文里只要出现星号，脚本就会报出所在行。」

> 发推前，先把漏在正文里的星号揪出来。
>
> 蜗牛工坊带了个小脚本，叫 lint_tweet.py。
>
> 把一篇推文存成文本，交给脚本查一遍。
>
> 第二行忘了删星号，它就报第二行。

这是第一版的节选。同一份素材还能写给两种读者：接到合作简报的人，需要知道主帖带链接时怎么过检查；团队编辑，则更关心哪些提醒会卡住交稿。[看素材、三篇完整正文和取图建议](examples/open-source/README.md)

## 跑一次

下载或克隆仓库，在根目录打开终端。以下命令将 Skill 安装到**当前项目**，适合先用 Codex 试写。

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination .agents/skills/ -Recurse -Force
```

**macOS / Linux**

```sh
mkdir -p .agents/skills
cp -R skills/snail-viral-post .agents/skills/
```

在这个项目里开启新的 Codex 会话，把下面这段发给它。每次生成的措辞可以不同，核稿时回到同一份素材。

```text
用 $snail-viral-post 读取 examples/open-source/source.md。
给中文 X 创作者写三篇短推，每篇约 60–140 字。
分别写发帖前找星号、合作方要求主帖带链接、团队严格交稿。
每版附上对应的素材原句和取图位置。
```

常用 Claude Code、Gemini CLI 或 Cursor？每个客户端的目录、调用方式和个人安装位置都列在[安装指南](docs/install.md)。

## 根据素材选写法

| 手里的素材 | 工坊优先处理什么 |
| --- | --- |
| 开源项目、Agent Skill、AI 工作流 | 尽早点名。读者要装什么、用哪一步、哪里有限制，按实际操作写。 |
| 品牌合作、活动简报 | 明示合作，写清谁能参加、要付出什么、何时截止。[看虚构简报如何变成三版合作稿](examples/partnership/README.md) |
| 新闻、更新、优惠 | 聚焦一个变化，找出受影响的人和支持这个判断的原句。 |
| X Articles | 围绕一个主旨展开，保留过程、细节和适用边界。 |

96 组开头按场景查阅。素材里有耗时记录，才写时间差；有资格限制，就把那条限制提前。用户可以指定篇幅、篇数和语言。[开头索引](skills/snail-viral-post/references/hooks.md) · [完整编辑流程](skills/snail-viral-post/SKILL.md)

## 发之前查格式

把一篇推文的**正文**存成 UTF-8 文本。校验器只用 Python 标准库，打印需要查看的行号。可先用仓库里的稿件试一下（Windows 可把 `python` 换成 `py -3`）。

```sh
python scripts/lint_tweet.py examples/open-source/post.txt --strict
```

这篇示例应输出 `OK`。空正文、星号会报错。超长行、宣传套话、多标签和主帖外链会提醒。加 `--strict` 可让提醒也阻止交稿；合作方明确要求带链接时，加 `--allow-link` 仅放行链接。出处、数字和真实使用体验仍由编辑逐条核对。[复现报错和放行示例](examples/open-source/source.md)

## 参与编辑

遇到值得收录的开头，欢迎带上素材原句、改写和适用场景。想改校验规则，可以先在真实稿件上跑一次，再带着命中或误报的那一行来讨论。[贡献说明](CONTRIBUTING.md) · [版本记录](CHANGELOG.md) · [MIT 许可](LICENSE) · [品牌图片](assets/brand-kit/README.md)
