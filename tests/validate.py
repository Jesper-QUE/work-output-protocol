from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
files = list(root.rglob("*.md"))
assert len(files) >= 13
skill = root / "skill/work-output-protocol/SKILL.md"
s = skill.read_text()
assert s.startswith("---\nname: work-output-protocol\ndescription: ")
assert len(s.splitlines()) < 500
for p in files:
    s = p.read_text()
    assert s.count("```") % 2 == 0, p
    for link in re.findall(r'\]\(([^)]+)\)', s):
        if not link.startswith(("https://", "http://", "#")):
            assert (p.parent / link.split("#")[0]).exists(), (p,link)
    for diagram in re.findall(r'```mermaid\n(.*?)\n```',s,re.S):
        assert diagram.startswith("flowchart "), p
assert "MIT License" in (root/"LICENSE").read_text()
assert (120-42)/120 == .65
print(f"PASS: {len(files)} Markdown files; frontmatter, relative links, fences, basic diagram syntax and example arithmetic.")
print("Not checked: Mermaid renderer, live skills execution, human outcomes.")
