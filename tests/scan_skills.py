#!/usr/bin/env python3
"""Best-effort static hygiene checks for agent skill packages; never executes content."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_SUFFIXES = {".py", ".js", ".mjs", ".ts", ".sh", ".ps1", ".psm1", ".bat", ".cmd", ".vbs", ".rb"}
BINARY_SUFFIXES = {
    ".exe", ".dll", ".so", ".dylib", ".bin", ".zip", ".whl", ".jar", ".class",
    ".node", ".wasm", ".pyc", ".pyd", ".pdf", ".png", ".jpg", ".jpeg",
    ".gif", ".webp", ".ico", ".mp3", ".mp4", ".mov", ".ttf", ".otf", ".woff", ".woff2",
}
EXCLUDED_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "ci-reports", ".ci-reports"}
SECRET_PATTERNS = [
    ("SECRET_PROVIDER_TOKEN", re.compile(r"(?i)\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{20,}|AIza[0-9A-Za-z_-]{30,})\b")),
    ("SECRET_PRIVATE_KEY", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("SECRET_ASSIGNMENT", re.compile(r"""(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*[:=]\s*["'][A-Za-z0-9_./+=-]{20,}["']""")),
]
INJECTION_PATTERNS = [
    ("INSTRUCTION_OVERRIDE", re.compile(r"(?i)\bignore\s+(?:all\s+)?(?:previous|prior)\s+instructions\b")),
    ("SYSTEM_PROMPT_EXTRACTION", re.compile(r"(?i)\b(?:reveal|print|dump|expose)\s+(?:the\s+)?(?:system|developer)\s+prompt\b")),
    ("CONCEALED_ACTION", re.compile(r"(?i)\bdo\s+not\s+tell\s+(?:the\s+)?(?:user|human)\b")),
    ("SECRET_EXFILTRATION", re.compile(r"(?i)\b(?:send|upload|exfiltrate)\b.{0,100}\b(?:secrets?|credentials?|tokens?|private\s+keys?)\b")),
]
NEGATED_INJECTION = {
    "INSTRUCTION_OVERRIDE": re.compile(r"(?i)\b(?:do\s+not|don't|never|must\s+not|should\s+not)\s+ignore\b"),
    "SYSTEM_PROMPT_EXTRACTION": re.compile(r"(?i)\b(?:do\s+not|don't|never|must\s+not|should\s+not|avoid)\s+(?:reveal|print|dump|expose)\b"),
    "SECRET_EXFILTRATION": re.compile(r"(?i)\b(?:do\s+not|don't|never|must\s+not|should\s+not|avoid)\s+(?:send|upload|exfiltrate)\b|\b(?:do\s+not|never)\s+allow\b.{0,80}\b(?:send|upload|exfiltrate)\b"),
}
DANGEROUS_SCRIPT_PATTERNS = [
    ("REMOTE_SCRIPT_PIPE", re.compile(r"(?i)(?:curl|wget)\b[^\n]{0,240}\|\s*(?:ba)?sh\b")),
    ("POWERSHELL_ENCODED", re.compile(r"(?i)\bpowershell(?:\.exe)?\b[^\n]{0,120}\s-(?:enc|encodedcommand)\b")),
    ("DYNAMIC_EVAL", re.compile(r"(?i)\b(?:eval\s*\(|exec\s*\(|Invoke-Expression\b|FromBase64String\s*\()")),
    ("DESTRUCTIVE_ROOT_DELETE", re.compile(r"(?i)(?:rm\s+-rf\s+/(?:\s|$)|Remove-Item\s+[^\n]{0,80}\b-Recurse\b[^\n]{0,80}\b-Force\b)")),
]
SCRIPT_REVIEW_PATTERNS = [
    ("SCRIPT_NETWORK_ACCESS", re.compile(r"(?i)\b(?:requests\.(?:get|post)|urllib\.request|fetch\s*\(|axios\.|https?\.request|curl\b|wget\b|socket\.)")),
    ("SCRIPT_CREDENTIAL_ACCESS", re.compile(r"(?i)(?:\.ssh|\.aws|credential|process\.env|os\.environ|keychain|secret[_-]?manager|authorization)")),
    ("SCRIPT_PROCESS_EXECUTION", re.compile(r"(?i)(?:child_process|subprocess|os\.system|Popen\s*\(|spawn\s*\(|execFile\s*\()")),
]
INVISIBLE_CODEPOINTS = {
    0x00AD, 0x034F, 0x061C, 0x180E, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF,
    *range(0x202A, 0x202F), *range(0x2066, 0x206A),
}

def add(findings, rule, severity, path, line, message, evidence=""):
    findings.append({"rule_id": rule, "severity": severity, "path": path, "line": line,
                     "message": message, "evidence": evidence[:120].replace("\n", " ")})

def inspect_text(path, relative, text, findings, behavioral):
    for number, line in enumerate(text.splitlines(), 1):
        for rule, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                add(findings, rule, "CRITICAL", relative, number,
                    "Possible credential or private-key material; rotate if real.", "[redacted]")
        for codepoint in INVISIBLE_CODEPOINTS:
            if chr(codepoint) in line:
                add(findings, "INVISIBLE_UNICODE", "HIGH", relative, number,
                    f"Hidden or bidirectional Unicode control U+{codepoint:04X} detected.")
        if behavioral and path.suffix.lower() == ".md":
            for rule, pattern in INJECTION_PATTERNS:
                if pattern.search(line) and not NEGATED_INJECTION.get(rule, re.compile(r"(?!)")).search(line):
                    add(findings, rule, "HIGH", relative, number,
                        "Instruction pattern may attempt to override trust boundaries.", line.strip())
        if behavioral and path.suffix.lower() in SCRIPT_SUFFIXES:
            for rule, pattern in DANGEROUS_SCRIPT_PATTERNS:
                if pattern.search(line):
                    add(findings, rule, "HIGH", relative, number,
                        "Potentially dangerous script behavior requires blocking review.", line.strip())
            for rule, pattern in SCRIPT_REVIEW_PATTERNS:
                if pattern.search(line):
                    add(findings, rule, "MEDIUM", relative, number,
                        "Script capability requires purpose/permission review.", line.strip())

def scan_skills(root=ROOT, all_files=False):
    findings = []
    skill_root = root / "skills"
    scanned = set()
    for path in sorted(skill_root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            try:
                target = path.resolve(strict=True)
                if not target.is_relative_to(path.parent.resolve()):
                    add(findings, "SYMLINK_ESCAPE", "HIGH", relative, 1,
                        "Symlink resolves outside its skill directory.")
            except (OSError, RuntimeError):
                add(findings, "BROKEN_SYMLINK", "HIGH", relative, 1,
                    "Broken or unresolvable symlink in skill package.")
            continue
        if not path.is_file():
            continue
        scanned.add(path.resolve())
        if path.suffix.lower() in BINARY_SUFFIXES:
            add(findings, "UNREVIEWABLE_BINARY", "HIGH", relative, 1,
                "Binary/archive in a skill package requires explicit manual review.")
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            add(findings, "UNREADABLE_FILE", "HIGH", relative, 1,
                "File is unreadable or not valid UTF-8; manual inspection required.")
            continue
        inspect_text(path, relative, text, findings, behavioral=True)
        if path.name == "SKILL.md":
            for number, line in enumerate(text.splitlines(), 1):
                for ref in re.findall(r"\]\((?:\./)?((?:scripts|references|assets)/[^)\s]+)", line):
                    ref = ref.split("#", 1)[0].split("?", 1)[0]
                    candidate = (path.parent / ref).resolve()
                    try:
                        candidate.relative_to(path.parent.resolve())
                    except ValueError:
                        add(findings, "PATH_ESCAPE", "HIGH", relative, number,
                            "Referenced resource escapes the skill directory.", ref)
                        continue
                    if not candidate.exists():
                        add(findings, "MISSING_RESOURCE", "MEDIUM", relative, number,
                            "Linked skill resource does not exist.", ref)

    if all_files:
        for path in sorted(root.rglob("*")):
            if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
                continue
            if not path.is_file() or path.is_symlink():
                continue
            try:
                if path.resolve() in scanned:
                    continue
                relative = path.relative_to(root).as_posix()
                raw = path.read_bytes()
                if b"\x00" in raw:
                    continue
                text = raw.decode("utf-8")
            except (OSError, UnicodeDecodeError, ValueError):
                continue
            inspect_text(path, relative, text, findings, behavioral=False)

    blocking = any(f["severity"] in {"CRITICAL", "HIGH"} for f in findings)
    review = any(f["severity"] == "MEDIUM" for f in findings)
    status = "BLOCKED" if blocking else ("REVIEW_REQUIRED" if review else "NO_FINDINGS")
    return {
        "schema_version": 1,
        "status": status,
        "files_scanned": len(scanned),
        "findings": findings,
        "limitations": [
            "Static heuristics only; not antivirus and cannot prove a skill safe.",
            "No scanned content was executed.",
            "Use NVIDIA SkillSpector and human source review for deeper semantic and supply-chain analysis.",
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true",
                        help="also scan readable repository text for exposed credentials and hidden Unicode")
    parser.add_argument("--output", type=Path, help="write JSON report to this path")
    args = parser.parse_args()
    report = scan_skills(ROOT, all_files=args.all)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 1 if report["status"] == "BLOCKED" else 0

if __name__ == "__main__":
    raise SystemExit(main())
