"""Compact survey of a project folder. Prints Markdown. Never prints file contents.

Usage: python scan.py [folder] [--depth 2] [--max 60]
Standard library only. Works on Windows, macOS, and Linux.
"""
import argparse
import os
import platform
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

SKIP = {
    ".git", "node_modules", ".venv", "venv", "env", "__pycache__", ".next", ".nuxt", ".astro",
    "dist", "build", "out", "target", "vendor", ".cache", ".pytest_cache", ".idea", ".gradle",
    ".dart_tool", "Pods", "coverage", ".turbo", ".svelte-kit", ".ipynb_checkpoints",
}
AGENT_FILES = {
    "agents.md", "claude.md", "gemini.md", ".cursorrules", ".windsurfrules", "copilot-instructions.md",
}
MANIFESTS = {
    "package.json", "pyproject.toml", "requirements.txt", "environment.yml", "composer.json", "go.mod",
    "cargo.toml", "pom.xml", "build.gradle", "build.gradle.kts", "pubspec.yaml", "gemfile",
    "dockerfile", "docker-compose.yml", "compose.yml", "vercel.json", "wrangler.toml", "wrangler.jsonc",
    "project.godot", "makefile", "supabase", "astro.config.mjs", "next.config.js", "next.config.ts",
}
SECRET_NAME = re.compile(
    r"^\.env(?!\.(example|sample|template)$)|\.(pem|key|p12|pfx|keystore|jks)$|^id_(rsa|ed25519)$|"
    r"service[-_]?account.*\.json$|credentials.*\.(json|txt|csv)$", re.I)
BRIEF_NAME = re.compile(
    r"brief|panduan|guide|rubri[ck]|rulebook|ketentuan|juknis|soal|tugas|assignment|syllabus|silabus|"
    r"template|kontrak|contract|proposal|prd|spec|requirements|catatan|notes|readme", re.I)
MEMORY = re.compile(r"^(contexts?|memory|memory-bank|\.ai)/(00[-_])?(index|readme|progress|activecontext)\.md$", re.I)
DOCS = {".pdf", ".docx", ".doc", ".pptx", ".ppt", ".md", ".txt", ".xlsx", ".odt", ".rtf", ".tex"}
LARGE = 5 * 1024 * 1024


def size(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def git(root, *args):
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=10,
            encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def strip_credentials(url):
    return re.sub(r"(://)[^/@\s]+@", r"\1", url)


def walk(root):
    for folder, names, files in os.walk(root):
        names[:] = sorted(n for n in names if n not in SKIP)
        for name in sorted(files):
            path = Path(folder) / name
            try:
                info = path.stat()
            except OSError:
                continue
            yield path.relative_to(root), info.st_size, info.st_mtime


def tree(files, depth):
    counts = Counter()
    for rel, *_ in files:
        parents = rel.parts[:-1]
        for level in range(1, min(len(parents), depth) + 1):
            counts["/".join(parents[:level])] += 1
    return sorted(counts.items())


def section(title, rows, limit):
    if not rows:
        return
    print(f"\n## {title}")
    for row in rows[:limit]:
        print(f"- {row}")
    if len(rows) > limit:
        print(f"- ... and {len(rows) - limit} more")


def guess(files, manifests):
    if not files:
        return "empty"
    work = [f for f in files if f[0].suffix.lower() not in DOCS and not f[0].name.startswith(".")]
    if not work and not manifests:
        return "brief or documents only"
    return "has existing work (half-done, legacy, or finished: check by running or reading it)"


def main():
    parser = argparse.ArgumentParser(description="Compact survey of a project folder.")
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument("--depth", type=int, default=2)
    parser.add_argument("--max", type=int, default=60, help="rows per section")
    args = parser.parse_args()

    root = Path(args.folder).expanduser().resolve()
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")

    files = list(walk(root))
    lower = [(rel, rel.name.lower()) for rel, *_ in files]
    manifests = [str(rel) for rel, name in lower if name in MANIFESTS or name.endswith((".sln", ".csproj"))]

    print(f"# Survey of {root.name}")
    print(f"- System: {platform.system()} {platform.release()} ({platform.machine()}), Python {platform.python_version()}")
    print(f"- Files: {len(files)}, {size(sum(f[1] for f in files))} (dependencies and build folders skipped)")
    print(f"- Looks: {guess(files, manifests)}")
    memory = [str(rel) for rel, *_ in files if MEMORY.search(rel.as_posix())]
    print(f"- Project memory: {'yes, resume from ' + memory[0] if memory else 'none found'}")

    inside = git(root, "rev-parse", "--is-inside-work-tree")
    if inside == "true":
        changed = git(root, "status", "--porcelain") or ""
        remotes = sorted({strip_credentials(line.split()[1]) for line in (git(root, "remote", "-v") or "").splitlines()})
        last = git(root, "log", "-1", "--format=%cs %s") or "no commits yet"
        branch = git(root, "branch", "--show-current") or "detached"
        print(f"- Git: branch {branch}, {len(changed.splitlines())} uncommitted, last commit: {last}")
        print(f"- Remote: {', '.join(remotes) if remotes else 'none'}")
    else:
        print("- Git: not a repository, or git is not installed")

    types = Counter(rel.suffix.lower() or "(none)" for rel, *_ in files)
    if types:
        print("- Types: " + ", ".join(f"{ext} {n}" for ext, n in types.most_common(12)))

    section("Agent files already here (read first, never overwrite)",
            [str(rel) for rel, name in lower if name in AGENT_FILES], args.max)
    section("Possible briefs and guides",
            [f"{rel} ({size(n)})" for rel, n, _ in files
             if rel.suffix.lower() in DOCS and BRIEF_NAME.search(rel.name)], args.max)
    section("Manifests and settings", manifests, args.max)
    section("Folders (files inside)", [f"{name}/ ({n})" for name, n in tree(files, args.depth)], args.max)
    section("Files at the top", [f"{rel} ({size(n)})" for rel, n, _ in files if len(rel.parts) == 1], args.max)
    section("Recently changed",
            [f"{datetime.fromtimestamp(t):%Y-%m-%d %H:%M} {rel}" for rel, _, t in sorted(files, key=lambda f: -f[2])[:8]], 8)
    section("Large files (read by outline or sample)",
            [f"{rel} ({size(n)})" for rel, n, _ in sorted(files, key=lambda f: -f[1]) if n > LARGE], 15)
    section("Names that look like secrets (do not open or print)",
            [str(rel) for rel, _ in lower if SECRET_NAME.search(rel.name)], 20)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
