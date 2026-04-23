"""Check a repository for obvious publish blockers such as secrets or missing docs."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

EXCLUDE_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
}

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "docs/HANDOFF.md",
    "docs/getting-started.md",
    "docs/archive-manifest.md",
    "docs/public-release-notes.md",
    "docs/start-prompts/initial-codex-message.md",
    "docs/article/codex-office-article.md",
    "docs/article/codex-office-article.docx",
    "docs/SCRIPT-REGISTRY.md",
    "docs/SKILL-REGISTRY.md",
    "docs/AGENT-REGISTRY.md",
]

BLOCKED_EXTENSIONS = {".pem", ".p12", ".key"}
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{16,}"),
    re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"),
    re.compile(r"OPENAI_API_KEY\s*="),
    re.compile(r"ANTHROPIC_API_KEY\s*="),
]


def build_local_reference_patterns() -> list[re.Pattern[str]]:
    unix_prefixes = [
        "/" + "Users/",
        "/" + "home/",
        "/" + "Volumes/",
    ]
    patterns = [re.compile(rf"{re.escape(prefix)}[^\s\"']+") for prefix in unix_prefixes]
    patterns.append(re.compile(r"[A-Za-z]:\\\\Users\\\\[^\s\"']+"))
    patterns.append(re.compile(r"https?://(?:localhost|127\.0\.0\.1|0\.0\.0\.0)(?::\d+)?"))
    return patterns


LOCAL_REFERENCE_PATTERNS = build_local_reference_patterns()


def should_skip(path: Path) -> bool:
    return any(part in EXCLUDE_DIRS for part in path.parts)


def scan(root: Path) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []

    for required in REQUIRED_FILES:
        required_path = root / required
        if not required_path.exists():
            issues.append(
                {
                    "kind": "missing_required_file",
                    "path": required,
                    "message": f"Required file is missing: {required}",
                }
            )

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if should_skip(relative):
            continue

        if path.is_file() and path.suffix.lower() in BLOCKED_EXTENSIONS:
            issues.append(
                {
                    "kind": "blocked_extension",
                    "path": str(relative),
                    "message": f"Blocked extension for publish: {path.suffix}",
                }
            )

        if not path.is_file():
            continue

        if path.name.startswith(".env"):
            issues.append(
                {
                    "kind": "env_file",
                    "path": str(relative),
                    "message": "Environment file present in repository",
                }
            )
            continue

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                issues.append(
                    {
                        "kind": "secret_like_pattern",
                        "path": str(relative),
                        "message": f"Potential secret-like pattern matched: {pattern.pattern}",
                    }
                )
                break

        for pattern in LOCAL_REFERENCE_PATTERNS:
            if pattern.search(text):
                issues.append(
                    {
                        "kind": "local_reference",
                        "path": str(relative),
                        "message": f"Local path or local service URL matched: {pattern.pattern}",
                    }
                )
                break

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Check for common publish blockers")
    parser.add_argument("root", type=Path, nargs="?", default=Path("."))
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    issues = scan(args.root.resolve())

    if args.json:
        print(json.dumps(issues, ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("No obvious publish blockers found.")
        else:
            print("Publish blockers found:")
            for issue in issues:
                print(f"- [{issue['kind']}] {issue['path']}: {issue['message']}")

    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
