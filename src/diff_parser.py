"""Parse unified diff format into structured hunks."""
from dataclasses import dataclass
import re


@dataclass
class DiffHunk:
    filename: str
    start_line: int
    end_line: int
    content: str
    added_lines: list[int]
    removed_lines: list[int]


def parse_unified_diff(diff_text: str) -> list[DiffHunk]:
    """Parse a unified diff into structured hunks."""
    hunks = []
    current_file = ""
    current_content = []
    start_line = 0
    added = []
    removed = []
    line_num = 0

    for line in diff_text.split("\n"):
        if line.startswith("diff --git"):
            if current_file and current_content:
                hunks.append(DiffHunk(
                    filename=current_file, start_line=start_line,
                    end_line=line_num, content="\n".join(current_content),
                    added_lines=added, removed_lines=removed,
                ))
            current_content = []
            added = []
            removed = []
            match = re.search(r"b/(.+)$", line)
            current_file = match.group(1) if match else ""

        elif line.startswith("@@"):
            match = re.search(r"\+(\d+)", line)
            if match:
                start_line = int(match.group(1))
                line_num = start_line

        elif line.startswith("+") and not line.startswith("+++"):
            current_content.append(line)
            added.append(line_num)
            line_num += 1

        elif line.startswith("-") and not line.startswith("---"):
            current_content.append(line)
            removed.append(line_num)

        else:
            current_content.append(line)
            line_num += 1

    if current_file and current_content:
        hunks.append(DiffHunk(
            filename=current_file, start_line=start_line,
            end_line=line_num, content="\n".join(current_content),
            added_lines=added, removed_lines=removed,
        ))

    return hunks
