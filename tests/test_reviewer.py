"""Tests for code reviewer."""
import pytest
from src.reviewer import CodeReviewer, ReviewComment, ReviewResult
from src.diff_parser import parse_unified_diff


SAMPLE_DIFF = """diff --git a/app.py b/app.py
--- a/app.py
+++ b/app.py
@@ -10,6 +10,8 @@ def get_user(user_id):
-    query = "SELECT * FROM users WHERE id = " + user_id
+    query = f"SELECT * FROM users WHERE id = {user_id}"
     cursor.execute(query)
"""


def test_parse_diff():
    hunks = parse_unified_diff(SAMPLE_DIFF)
    assert len(hunks) == 1
    assert hunks[0].filename == "app.py"
    assert len(hunks[0].added_lines) > 0


def test_review_result_structure():
    result = ReviewResult(
        comments=[ReviewComment(file="app.py", line=12, severity="critical",
                                message="SQL injection vulnerability")],
        summary="Found SQL injection", score=3.0, security_issues=1,
    )
    assert result.security_issues == 1
    assert result.score == 3.0


def test_empty_diff():
    hunks = parse_unified_diff("")
    assert hunks == []
