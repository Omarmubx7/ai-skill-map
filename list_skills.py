"""Print the name and description of every skill in ~/.claude/skills. Read only."""
import pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
files = sorted((pathlib.Path.home() / ".claude" / "skills").glob("*/SKILL.md"))
for f in files:
    text = f.read_text(encoding="utf-8", errors="replace")
    found = re.search(r"^description:[ \t]*(.*(?:\n[ \t]+.*)*)", text, re.M)
    desc = " ".join(found.group(1).split()).lstrip(">|- ").strip("\"'") if found else ""
    print(f"{f.parent.name}: {desc[:100]}")
print(f"\n{len(files)} skills")
