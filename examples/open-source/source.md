# 素材单 · 发稿前查一遍格式

这份素材单依据工坊自带的 [lint_tweet.py](../../scripts/lint_tweet.py) 编写。示例命令在仓库根目录运行，Windows 可将 `python` 换成 `py -3`。

## 编辑给的材料

1. 正文里只要出现星号，脚本就会报出所在行。空白正文也会报错。
2. 去掉一行首尾空白后，超过 35 个字符会收到提醒。
3. 默认情况下，正文出现以 `http://`、`https://` 或 `www.` 开头的网址会收到提醒。简报要求链接放主帖时，可以加 `--allow-link` 放行链接。
4. 普通模式遇到格式提醒仍可返回成功；严格模式遇到任何提醒都会返回失败。星号这类错误在两种模式下都会返回失败。
5. 脚本读取单篇纯文本正文，文件使用 UTF-8 编码，无须联网。事实、出处与措辞由编辑复核。

## 可复核的命令

先跑一篇干净正文。

```sh
python scripts/lint_tweet.py examples/open-source/post.txt --strict
```

在仓库根目录另存一份 UTF-8 的 `draft.txt`，内容如下。链接仅作为格式样本。

```text
看看说明。
**导出**是最后一步。
https://example.org
```

运行 `python scripts/lint_tweet.py draft.txt`。记录第 2 行的 STAR 和第 3 行的 LINK，随后删掉「导出」两边的星号，保留第二行正文。单独使用 `--strict` 会因链接提醒返回失败，加上 `--allow-link` 后这份草稿应显示 `OK`。
