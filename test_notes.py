"""Check links without requiring an Obsidian installation or network access."""

import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).parent
TRACKS = ["JavaScript", "Node.js", "Express.js", "React", "SQL", "FASTAPI"]


def test_course_index():
    notes = {path.relative_to(ROOT).as_posix() for track in TRACKS
             for path in (ROOT / track).glob("*.md")}
    index = (ROOT / "README.md").read_text(encoding="utf-8").split("## Note index")[1]
    links = [unquote(url) for url in re.findall(r"^- \[.*?\]\(([^)]+)\)", index, re.M)]
    assert len(links) == len(set(links))
    assert set(links) == notes
    for note in notes:
        assert (ROOT / note).read_text(encoding="utf-8").strip(), note


def test_obsidian_checklist():
    checklist = (ROOT / "Master Checklist.md").read_text(encoding="utf-8")
    targets = re.findall(r"\[\[([^\]]+)\]\]", checklist)
    assert targets
    for target in targets:
        matches = [path for track in TRACKS for path in (ROOT / track).glob("*.md")
                   if path.stem == target]
        assert len(matches) == 1, target
