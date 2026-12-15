import os
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "lint_tweet.py"


class DraftChecks(unittest.TestCase):
    def check_post(self, draft, args, expected_status, expected_text):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args], input=draft,
            capture_output=True, encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        self.assertEqual(result.returncode, expected_status, result.stderr)
        self.assertIn(expected_text, result.stdout)

    def test_clean(self):
        self.check_post("安装前先看兼容列表。", [], 0, "OK")

    def test_star_on_second_line(self):
        self.check_post("开头\n**正文**", [], 1, "2: error STAR")

    def test_link_preference(self):
        self.check_post("https://example.org", [], 0, "1: warning LINK")

    def test_required_link_can_pass(self):
        self.check_post("https://example.org/a#part", ["--allow-link", "--strict"], 0, "OK")

    def test_multiple_tags_across_lines(self):
        self.check_post("#工具\n\n#AI", ["--strict"], 1, "3: warning TAGS")

    def test_tag_after_chinese_text(self):
        self.check_post("推荐#开源，再聊聊#AI", ["--strict"], 1, "1: warning TAGS")

    def test_hash_in_programming_language_name(self):
        self.check_post("C#开发 #开源", ["--strict"], 0, "OK")

    def test_www_link(self):
        self.check_post("官网见www.example.org", [], 0, "1: warning LINK")

    def test_link_fragment_and_following_tags(self):
        self.check_post("https://x.co/#faq；#工具 #AI", ["--allow-link", "--strict"],
                        1, "1: warning TAGS")

    def test_www_fragment_is_not_a_tag(self):
        self.check_post("www.example.org/#faq #AI", ["--allow-link", "--strict"], 0, "OK")

    def test_long_line(self):
        self.check_post("中" * 36, [], 0, "1: warning LENGTH")

    def test_pr_language(self):
        self.check_post("重磅官宣", [], 0, "1: warning PR")

    def test_blank(self):
        self.check_post("  \n", [], 1, "error EMPTY")
