from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
errors = []
count = 0

for skill_file in sorted(SKILLS.glob("*/SKILL.md")):
    count += 1
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{skill_file}: missing YAML frontmatter at file start")
        continue
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not match:
        errors.append(f"{skill_file}: malformed frontmatter delimiters")
        continue
    frontmatter = match.group(1)
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
    description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
    if not name:
        errors.append(f"{skill_file}: missing or invalid name")
    elif name.group(1) != skill_file.parent.name:
        errors.append(f"{skill_file}: name does not match folder")
    if not description:
        errors.append(f"{skill_file}: missing description")
    if len(text.split()) > 5000:
        errors.append(f"{skill_file}: exceeds 5000 words; consider progressive disclosure")

if count == 0:
    errors.append("No skills found under skills/*/SKILL.md")

if errors:
    print("Skill validation FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Skill metadata validation passed for {count} skills.")
print("Note: this does not test discovery or behavior in any agent host.")
