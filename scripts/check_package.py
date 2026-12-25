"""Fail on drift or broken paths in the distributable skill package."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills" / "chief-skill"


def check():
    assert (ROOT / "SKILL.md").read_bytes() == (CORE / "SKILL.md").read_bytes(), "root mirror drift"
    assert (ROOT / "references" / "work-plan.md").read_bytes() == (CORE / "references" / "work-plan.md").read_bytes(), "reference mirror drift"
    text = (CORE / "SKILL.md").read_text(encoding="utf-8")
    assert re.match(r"^---\nname: chief-skill\ndescription: .+\n", text), "frontmatter missing"
    for link in re.findall(r"\[[^\]]+\]\((references/[^)]+)\)", text):
        assert (CORE / link).is_file(), f"missing reference {link}"
    ui = (CORE / "agents" / "openai.yaml").read_text(encoding="utf-8")
    assert 'display_name: "Chief Skill"' in ui and '$chief-skill' in ui, "UI metadata incomplete"
    manifests = [ROOT / n for n in (".codex-plugin/plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json", "qwen-extension.json", "plugin.json") if (ROOT / n).is_file()]
    assert len(manifests) >= 3, "missing distribution manifests"
    for path in manifests:
        obj = json.loads(path.read_text(encoding="utf-8-sig"))
        assert obj.get("name"), f"missing name in {path.name}"
        assert not obj.get("hooks"), f"unexpected executable hooks in {path.name}"
        skills = obj.get("skills")
        if isinstance(skills, str):
            assert (ROOT / skills).exists(), f"missing skills path {skills} in {path}"
        if isinstance(skills, list):
            for value in skills:
                if isinstance(value, str):
                    assert (ROOT / value).exists(), f"missing skills path {value}"
    print(f"PASS: mirrored core, references, UI metadata, {len(manifests)} manifest(s) parse with no configured hooks.")
    print("NOTE: structural validation only; individual hosts must still be tested at runtime.")


if __name__ == "__main__":
    try:
        check()
    except (AssertionError, OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
