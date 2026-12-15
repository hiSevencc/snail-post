# Snail Viral Post Workshop

![Workshop cover with the snail mascot holding a post](assets/brand-kit/02-github-cover.png)

[简体中文](README.md) · **English**　|　[Installation](docs/install.md) · [Sample drafts](examples/open-source/README.md) · [Hook library](skills/snail-viral-post/references/hooks.md)

What would make you send this to a friend? Snail Viral Post Workshop helps people write Chinese X posts in that voice. Give it a project link, a campaign brief or a half-written thought. It looks for the detail a reader can use, then draws on 96 opening patterns across 19 categories. If cutting “Huge news!” leaves the opening with nothing to say, it tries again.

By default you get three drafts with different angles. Each comes with a source excerpt and a suggestion for exactly what to screenshot. You can also ask for English, bilingual copy, a single post or a long-form article.

## What changes on the page?

The source for our own linter says that a stray asterisk reports the line where it appears. The tool draft opens with **“发推前，先把漏在正文里的星号揪出来。”** In English: *Before you post, catch the stray asterisks in your draft.*

The same brief yields two other stories. A sponsored writer needs to keep a required link in the post. A team editor wants warnings to block a handoff. Each draft answers its reader's next practical question. [Read the three Chinese drafts alongside their evidence](examples/open-source/README.md).

## Try it in Codex

From the root of a downloaded or cloned copy, install the skill into the current project.

```sh
mkdir -p .agents/skills
cp -R skills/snail-viral-post .agents/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -LiteralPath skills/snail-viral-post -Destination .agents/skills/ -Recurse -Force
```

Open a new Codex session in this project and send:

```text
Use $snail-viral-post to read examples/open-source/source.md.
Write three short Chinese posts for X, around 60–140 Chinese characters each.
Cover stray asterisks, a required link, and strict checks for a team handoff.
Under each draft, quote its supporting source and suggest a screenshot.
```

The [installation guide](docs/install.md) lists paths for Claude Code, Gemini CLI and Cursor as well as user-wide installation.

## How the editor works

- **Tools and workflows.** Name the tool early. Explain a concrete action, what it takes to run and where it stops being useful.
- **Partnerships.** Disclose the relationship. Preserve eligibility, costs, deadlines and what participants actually receive. [Fictional partnership brief and three worked drafts](examples/partnership/README.md)
- **News and articles.** A short update centres on one change. A longer article follows one argument through examples and a conversational ending.
- **Openings.** The library contains 96 patterns. Specific numbers and first-person experience require evidence in the supplied material. [Browse the Chinese hook library](skills/snail-viral-post/references/hooks.md)

## Check a draft

Run the optional standard-library Python CLI on one plain-text UTF-8 draft. An empty body or an asterisk fails the check. Long lines, PR phrases, extra hashtags and links produce warnings. Strict mode fails on warnings too. Use `--allow-link` for a brief that requires a link in the main post. Editors check the facts against the excerpts.

```sh
python scripts/lint_tweet.py examples/open-source/post.txt --strict
```

The sample prints `OK`. See the [worked failure case](examples/open-source/source.md) or run `python scripts/lint_tweet.py --help` for stdin and file options.

[Contribute a hook or a correction](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) · [Brand images](assets/brand-kit/README.md)
