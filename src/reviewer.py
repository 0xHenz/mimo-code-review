"""Core code review engine powered by MiMo reasoning."""
import json
from dataclasses import dataclass, field
from typing import Optional
from .llm_client import MiMoClient
from .diff_parser import parse_unified_diff, DiffHunk


@dataclass
class ReviewComment:
    file: str
    line: int
    severity: str  # "critical", "warning", "suggestion"
    message: str
    fix_suggestion: Optional[str] = None


@dataclass
class ReviewResult:
    comments: list[ReviewComment] = field(default_factory=list)
    summary: str = ""
    score: float = 0.0
    security_issues: int = 0


class CodeReviewer:
    """Automated code reviewer using MiMo reasoning models."""

    SYSTEM_PROMPT = """You are an expert code reviewer. Analyze the given diff and provide:
1. Security vulnerabilities (critical priority)
2. Logic errors or potential bugs
3. Performance issues
4. Code style and maintainability suggestions

For each issue, specify the file, line number, severity, and a concrete fix suggestion.
Use chain-of-thought reasoning to understand the full context of changes."""

    def __init__(self, model: str = "mimo-7b-rl", api_base: str = "http://localhost:8000/v1"):
        self.client = MiMoClient(model=model, api_base=api_base)

    def review_diff(self, diff_text: str, context: str = "") -> ReviewResult:
        """Review a unified diff and return structured feedback."""
        hunks = parse_unified_diff(diff_text)
        if not hunks:
            return ReviewResult(summary="No changes to review.", score=10.0)

        prompt = self._build_prompt(hunks, context)
        response = self.client.reason(prompt, system=self.SYSTEM_PROMPT)
        return self._parse_response(response, hunks)

    def review_pr(self, pr_number: int, repo: str) -> ReviewResult:
        """Review a GitHub PR by number."""
        from .github_client import fetch_pr_diff
        diff = fetch_pr_diff(repo, pr_number)
        context = f"PR #{pr_number} in {repo}"
        return self.review_diff(diff, context)

    def _build_prompt(self, hunks: list[DiffHunk], context: str) -> str:
        parts = [f"## Code Review Request\n\nContext: {context}\n"]
        for hunk in hunks:
            parts.append(f"### File: {hunk.filename} (lines {hunk.start_line}-{hunk.end_line})")
            parts.append(f"```\n{hunk.content}\n```\n")
        parts.append("Provide your review as JSON with fields: comments[], summary, score (0-10).")
        return "\n".join(parts)

    def _parse_response(self, response: str, hunks: list[DiffHunk]) -> ReviewResult:
        try:
            data = json.loads(response)
            comments = [
                ReviewComment(
                    file=c["file"], line=c["line"],
                    severity=c.get("severity", "suggestion"),
                    message=c["message"],
                    fix_suggestion=c.get("fix"),
                )
                for c in data.get("comments", [])
            ]
            return ReviewResult(
                comments=comments,
                summary=data.get("summary", ""),
                score=float(data.get("score", 5.0)),
                security_issues=sum(1 for c in comments if c.severity == "critical"),
            )
        except (json.JSONDecodeError, KeyError):
            return ReviewResult(summary=response[:500], score=5.0)
