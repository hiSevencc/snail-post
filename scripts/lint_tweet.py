"""Check the plain text body of one Chinese X post."""
import argparse
from pathlib import Path
import re
import sys

LINK = re.compile(
    r"(?:https?://|(?<![a-z0-9_.@-])www\.)[^\s<>，。！？；：、（）【】《》「」]+",
    re.IGNORECASE,
)
# A Chinese word can run directly into a tag. Keep C# and embedded ASCII names intact.
TAG = re.compile(r"(?<![a-zA-Z0-9_#])#[^\W_]\w*")
PR_TERMS = ("重磅官宣", "赋能", "生态闭环", "颠覆性革新", "强强联合",
            "引领行业", "未来已来", "致力于打造", "一站式解决方案", "携手共进")


def findings(body, allow_link):
    if not body.strip():
        yield 1, "error", "EMPTY", "正文为空"
    tags = 0
    for number, line in enumerate(body.splitlines(), 1):
        if "*" in line:
            yield number, "error", "STAR", "正文出现星号"
        if len(line.strip()) > 35:
            yield number, "warning", "LENGTH", "超过 35 个字符，检查手机端断句"
        if not allow_link and LINK.search(line):
            yield number, "warning", "LINK", "考虑将链接放入首评"
        new_tags = TAG.findall(LINK.sub(" ", line))
        if tags <= 1 < tags + len(new_tags):
            yield number, "warning", "TAGS", "全篇标签超过一个"
        tags += len(new_tags)
        for term in PR_TERMS:
            if term in line:
                yield number, "warning", "PR", f"考虑将「{term}」改成具体动作"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="UTF-8 file (default: stdin)")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    parser.add_argument("--allow-link", action="store_true", help="permit links in the post")
    args = parser.parse_args()
    try:
        raw = args.file.read_bytes() if args.file else sys.stdin.buffer.read()
        body = raw.decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f"Input error: {exc}\n")
    issues = list(findings(body, args.allow_link))
    for number, severity, code, message in issues:
        print(f"{number}: {severity} {code}  {message}")
    if not issues:
        print("OK")
    return int(any(args.strict or severity == "error" for _, severity, _, _ in issues))


if __name__ == "__main__":
    sys.exit(main())
