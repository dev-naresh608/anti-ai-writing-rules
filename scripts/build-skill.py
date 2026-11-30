"""Build the Claude Code skill folder from human-writing-rules.md.

human-writing-rules.md in the repo root is the full rulebook and the only file
you should edit by hand. This script splits it into SKILL.md (the core rules,
kept under 500 lines as Claude Code recommends) plus reference files that
Claude reads when it needs them.

Run it after every edit to the rulebook:

    python scripts/build-skill.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "human-writing-rules.md"
SKILL_DIR = ROOT / "skills" / "human-writing-rules"

CORE_SECTIONS = [1, 2, 3, 9, 13, 14]

REFERENCE_FILES = {
    "banned-words.md": ([4], "Banned vocabulary"),
    "banned-phrases.md": ([5, 6], "Banned phrases, openers and closers"),
    "patterns.md": ([7, 8], "Structural patterns and what to do instead"),
    "formats.md": ([10, 11], "Voice by format and Indian business English"),
    "examples.md": ([12], "Before and after examples"),
    "sources.md": ([15], "Sources"),
}

HOW_TO_USE = """How to use it:

- This file holds the core rules. The rest lives in reference files next to it. Before your first writing task in a session, read these three in full: [references/banned-words.md](references/banned-words.md) (section 4), [references/banned-phrases.md](references/banned-phrases.md) (sections 5 and 6) and [references/patterns.md](references/patterns.md) (sections 7 and 8).
- Before writing in a specific format (email, follow-up, LinkedIn post, caption, tweet, WhatsApp message, website copy, proposal, blog article, client update), read [references/formats.md](references/formats.md) (sections 10 and 11).
- When you are unsure what good output looks like, read [references/examples.md](references/examples.md) (section 12).
- [references/sources.md](references/sources.md) (section 15) lists the research behind the rules. You don't need it to write.
- Sections 2 and 3 below are hard rules about symbols and formatting. Follow them every time.
- Section 9 below is about honesty. It overrides any wish to sound specific.
- Section 13 below is the checklist you run silently before handing anything over.
- When you catch yourself reaching for a banned word or phrase, rewrite the sentence. Swapping in a synonym usually keeps the same robotic shape.

"""


def split_sections(text):
    """Return (frontmatter, {section_number: section_text})."""
    match = re.match(r"(---\n.*?\n---\n)", text, re.S)
    if not match:
        raise SystemExit("human-writing-rules.md must start with YAML frontmatter")
    frontmatter = match.group(1)
    body = text[match.end():]
    parts = re.split(r"(?m)^(?=## \d+\. )", body)
    sections = {}
    for part in parts:
        heading = re.match(r"## (\d+)\. ", part)
        if heading:
            sections[int(heading.group(1))] = part.rstrip("\n") + "\n"
    return frontmatter, sections


def main():
    text = SOURCE.read_text(encoding="utf-8").replace("\r\n", "\n")
    frontmatter, sections = split_sections(text)

    missing = [n for n in range(1, 16) if n not in sections]
    if missing:
        raise SystemExit(f"Sections not found in the rulebook: {missing}")

    section_one = re.sub(
        r"How to use it:\n.*?(?=When rules conflict)",
        lambda _: HOW_TO_USE,
        sections[1],
        flags=re.S,
    )
    if section_one == sections[1]:
        raise SystemExit("Could not find the 'How to use it' block in section 1")
    sections[1] = section_one

    core = frontmatter + "\n# Human Writing Rules\n\n"
    core += "\n".join(sections[n] for n in CORE_SECTIONS)

    references = SKILL_DIR / "references"
    references.mkdir(parents=True, exist_ok=True)
    (SKILL_DIR / "SKILL.md").write_text(core, encoding="utf-8", newline="\n")

    for filename, (numbers, title) in REFERENCE_FILES.items():
        content = f"# Human Writing Rules: {title}\n\n"
        content += (
            "Part of the human-writing-rules skill. Section numbers match "
            "SKILL.md and the full rulebook.\n\n"
        )
        content += "\n".join(sections[n] for n in numbers)
        (references / filename).write_text(content, encoding="utf-8", newline="\n")

    lines = core.count("\n")
    print(f"SKILL.md: {lines} lines")
    if lines >= 500:
        print("Warning: SKILL.md is 500 lines or more; consider moving detail to references.")
    for filename in REFERENCE_FILES:
        count = (references / filename).read_text(encoding="utf-8").count("\n")
        print(f"references/{filename}: {count} lines")


if __name__ == "__main__":
    main()
