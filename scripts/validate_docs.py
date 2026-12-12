from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = sorted(ROOT.rglob("*.md"))
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
errors = []

for file in MARKDOWN:
    text = file.read_text(encoding="utf-8")
    if text and not text.endswith("\n"):
        errors.append(f"{file.relative_to(ROOT)}: missing final newline")
    for number, line in enumerate(text.splitlines(), start=1):
        trailing = len(line) - len(line.rstrip(" "))
        if trailing not in (0, 2):
            errors.append(f"{file.relative_to(ROOT)}:{number}: invalid trailing whitespace")
        for target in LINK.findall(line):
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            resolved = (file.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"{file.relative_to(ROOT)}:{number}: broken local link: {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print(f"Validated {len(MARKDOWN)} Markdown files: local links and whitespace checks passed.")
